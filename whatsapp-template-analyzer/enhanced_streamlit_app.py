import streamlit as st
import json
import pandas as pd
from enhanced_analyzer import EnhancedWhatsAppAnalyzer
import pyperclip
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Enhanced WhatsApp Template Analyzer",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #25D366;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #128C7E;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .analysis-box {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .marketing {
        background-color: #FFE6E6;
        border-left: 5px solid #FF4444;
    }
    .utility {
        background-color: #E6F3FF;
        border-left: 5px solid #0066CC;
    }
    .enhanced-variant {
        background-color: #F0F8FF;
        border: 1px solid #87CEEB;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .strategy-box {
        background-color: #FFF8DC;
        border: 1px solid #DAA520;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .frame-preview {
        background-color: #F5F5F5;
        border: 2px solid #25D366;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .engagement-score {
        background: linear-gradient(135deg, #25D366, #128C7E);
        color: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        margin: 1rem 0;
    }
    .copy-button {
        background-color: #25D366;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
        margin: 0.5rem 0;
    }
    .export-button {
        background-color: #128C7E;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">Enhanced WhatsApp Template Analyzer</h1>', unsafe_allow_html=True)
    
    # Initialize analyzer
    analyzer = EnhancedWhatsAppAnalyzer()
    
    # Sidebar for input parameters
    st.sidebar.header("📋 Input Parameters")
    
    # Raw template input
    raw_template = st.sidebar.text_area(
        "Raw Template (Header/Body/Footer/Buttons)",
        height=200,
        placeholder="Enter your WhatsApp message template here..."
    )
    
    # Brand context
    st.sidebar.subheader("🏢 Brand Context (Optional)")
    brand_name = st.sidebar.text_input("Brand Name")
    brand_tone = st.sidebar.selectbox(
        "Brand Tone",
        ["Professional", "Casual", "Friendly", "Luxury", "Playful", "Other"]
    )
    product_category = st.sidebar.text_input("Product/Category")
    target_audience = st.sidebar.text_input("Target Audience")
    
    # Variables
    st.sidebar.subheader("🔤 Variables (Optional)")
    variables_input = st.sidebar.text_input(
        "Variables (comma-separated)",
        placeholder="name, order_id, amount"
    )
    
    # Frame and logo URLs
    st.sidebar.subheader("🖼️ Frame & Logo URLs (Optional)")
    frame_image_url = st.sidebar.text_input("Frame Image URL")
    gupshup_logo_url = st.sidebar.text_input("Gupshup Logo URL")
    
    # Hero cards
    st.sidebar.subheader("🎴 Hero Cards (Optional)")
    use_hero_cards = st.sidebar.checkbox("Include Hero Cards")
    
    hero_cards = []
    if use_hero_cards:
        col1, col2, col3 = st.sidebar.columns(3)
        with col1:
            title = st.text_input("Title", key="hero_title")
        with col2:
            price = st.text_input("Price Label", key="hero_price")
        with col3:
            strike_price = st.text_input("Strike Price", key="hero_strike")
        
        if title or price or strike_price:
            hero_cards = [{
                "title": title or "",
                "price_label": price or "",
                "strike_price_label": strike_price or ""
            }]
    
    # Analyze button
    analyze_button = st.sidebar.button("🚀 Analyze Template", type="primary")
    
    # Main content area
    if analyze_button and raw_template:
        st.markdown('<h2 class="section-header">📊 Analysis Results</h2>', unsafe_allow_html=True)
        
        # Prepare brand context
        brand_context = {}
        if brand_name:
            brand_context['brand_name'] = brand_name
        if brand_tone:
            brand_context['brand_tone'] = brand_tone
        if product_category:
            brand_context['product_category'] = product_category
        if target_audience:
            brand_context['target_audience'] = target_audience
        
        # Parse variables
        variables = []
        if variables_input:
            variables = [v.strip() for v in variables_input.split(',') if v.strip()]
        
        # Perform comprehensive analysis
        try:
            results = analyzer.analyze_template_comprehensive(
                raw_template=raw_template,
                brand_context=brand_context,
                variables=variables,
                frame_image_url=frame_image_url,
                gupshup_logo_url=gupshup_logo_url,
                hero_cards=hero_cards
            )
            
            display_comprehensive_results(results, analyzer)
            
        except Exception as e:
            st.error(f"Error during analysis: {str(e)}")
            st.exception(e)
    
    elif not raw_template and analyze_button:
        st.warning("Please enter a template to analyze.")
    
    # Sample templates
    if not analyze_button:
        st.markdown('<h2 class="section-header">💡 Sample Templates</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Marketing Template")
            marketing_sample = """🎉 Exclusive Offer for {{name}}!

Get 50% OFF on all premium products this week only! 
Limited time deal - don't miss out on these amazing savings.

Shop now: [Shop Now]
Learn more: [Learn More]

Reply 'STOP' to unsubscribe"""
            
            if st.button("Load Marketing Sample", key="load_marketing"):
                st.session_state.raw_template = marketing_sample
                st.rerun()
        
        with col2:
            st.subheader("Utility Template")
            utility_sample = """Order Confirmation

Hi {{name}}, your order #{{order_id}} has been confirmed.

Order Details:
- Product: Premium Widget
- Amount: ${{amount}}
- Delivery: 3-5 business days

Track your order: [Track Order]

Reply 'STOP' to unsubscribe"""
            
            if st.button("Load Utility Sample", key="load_utility"):
                st.session_state.raw_template = utility_sample
                st.rerun()

def display_comprehensive_results(results, analyzer):
    """Display comprehensive analysis results"""
    
    # Variables detection
    st.markdown('<h3 class="section-header">🔤 Variables Detected</h3>', unsafe_allow_html=True)
    if results['variables']:
        variables_text = ", ".join([f"`{{{{{var}}}}}`" for var in results['variables']])
        st.info(f"**Variables found:** {variables_text}")
    else:
        st.info("No variables detected in the template.")
    
    # Classification
    st.markdown('<h3 class="section-header">🏷️ Template Classification</h3>', unsafe_allow_html=True)
    classification = results['classification']
    
    category_class = "marketing" if classification['type'] == "Marketing" else "utility"
    st.markdown(f"""
    <div class="analysis-box {category_class}">
        <h4>Type: {classification['type']}</h4>
        <p><strong>Confidence:</strong> {classification['confidence']}</p>
        <p><strong>Reasoning:</strong> {classification['reasoning']}</p>
        <p><strong>Marketing Score:</strong> {classification['marketing_score']}</p>
        <p><strong>Utility Score:</strong> {classification['utility_score']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Policy compliance
    st.markdown('<h3 class="section-header">✅ Policy Compliance</h3>', unsafe_allow_html=True)
    policy_check = results['policy_check']
    
    if policy_check['compliant']:
        st.success("✅ Template is compliant with WhatsApp policies!")
    else:
        st.error("❌ Template has compliance issues:")
        for issue in policy_check['issues']:
            st.error(f"• {issue}")
        
        if policy_check['risk_flags']:
            st.warning(f"**Risk Flags:** {', '.join(policy_check['risk_flags'])}")
    
    # Enhanced variants (for Marketing only)
    if results['enhanced_variants']:
        st.markdown('<h3 class="section-header">🚀 Enhanced Marketing Variants</h3>', unsafe_allow_html=True)
        
        for i, variant in enumerate(results['enhanced_variants']):
            with st.expander(f"{variant['name']} - {variant['description']}"):
                st.markdown(f"""
                <div class="enhanced-variant">
                    <h5>{variant['name']}</h5>
                    <p><em>{variant['description']}</em></p>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px; border: 1px solid #ddd;">
                        <pre style="white-space: pre-wrap;">{variant['content']}</pre>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Copy button
                if st.button(f"Copy {variant['name']}", key=f"copy_variant_{i}"):
                    pyperclip.copy(variant['content'])
                    st.success("Copied to clipboard!")
    
    # 24-hour strategy
    if results['strategy_24h']['inside_24h'] or results['strategy_24h']['reopen_after_24h']:
        st.markdown('<h3 class="section-header">⏰ 24-Hour Strategy</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if results['strategy_24h']['inside_24h']:
                st.markdown("""
                <div class="strategy-box">
                    <h5>Inside 24h - Respectful Reminder</h5>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px;">
                        <pre style="white-space: pre-wrap;">{}</pre>
                    </div>
                </div>
                """.format(results['strategy_24h']['inside_24h']), unsafe_allow_html=True)
        
        with col2:
            if results['strategy_24h']['reopen_after_24h']:
                st.markdown("""
                <div class="strategy-box">
                    <h5>After 24h - Compliant Re-open</h5>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px;">
                        <pre style="white-space: pre-wrap;">{}</pre>
                    </div>
                </div>
                """.format(results['strategy_24h']['reopen_after_24h']), unsafe_allow_html=True)
    
    # Frame preview
    st.markdown('<h3 class="section-header">🖼️ Frame Preview</h3>', unsafe_allow_html=True)
    frame_preview = results['frame_preview']
    
    st.markdown(f"""
    <div class="frame-preview">
        <h5>WhatsApp Frame Configuration</h5>
        <div style="background-color: white; padding: 1rem; border-radius: 5px;">
            <p><strong>Frame Image:</strong> {frame_preview['frame_image_url'] or 'None'}</p>
            <p><strong>Overlay Logo:</strong> {frame_preview['overlay_logo_url'] or 'None'}</p>
            <p><strong>Top Badge:</strong> {frame_preview['top_badge_text']}</p>
            <p><strong>Subhead:</strong> {frame_preview['subhead_text']}</p>
            <p><strong>Primary Button:</strong> {frame_preview['primary_button_label']}</p>
            <p><strong>Unsubscribe Line:</strong> {frame_preview['unsubscribe_line']}</p>
            
            <h6>Body Lines:</h6>
            <ul>
                {''.join([f'<li>{line}</li>' for line in frame_preview['body_lines']])}
            </ul>
            
            {f'<h6>Hero Cards:</h6><ul>{"".join([f"<li>{card}</li>" for card in frame_preview["hero_cards"]])}</ul>' if frame_preview['hero_cards'] else ''}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Engagement score
    st.markdown('<h3 class="section-header">📊 Engagement Score</h3>', unsafe_allow_html=True)
    engagement = results['engagement_score']
    
    st.markdown(f"""
    <div class="engagement-score">
        <h4>Overall Score: {engagement['overall_score']}/100</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Factor breakdown
    factors = engagement['factors']
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Clarity", f"{factors['clarity']}/100")
        st.metric("Relevance", f"{factors['relevance']}/100")
    
    with col2:
        st.metric("Urgency", f"{factors['urgency']}/100")
        st.metric("Interactivity", f"{factors['interactivity']}/100")
    
    with col3:
        st.metric("Personalization", f"{factors['personalization']}/100")
        st.metric("Trust", f"{factors['trust']}/100")
    
    # Export options
    st.markdown('<h3 class="section-header">💾 Export Results</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📋 Copy All Results to Clipboard"):
            results_text = format_results_for_copy(results)
            pyperclip.copy(results_text)
            st.success("All results copied to clipboard!")
    
    with col2:
        if st.button("📄 Export as JSON"):
            download_json(results)
    
    # Raw results (collapsible)
    with st.expander("🔍 View Raw Analysis Data"):
        st.json(results)

def format_results_for_copy(results):
    """Format results for clipboard copy"""
    text = "WhatsApp Template Analysis Results\n"
    text += "=" * 40 + "\n\n"
    
    # Basic info
    text += f"Template Type: {results['classification']['type']}\n"
    text += f"Confidence: {results['classification']['confidence']}\n"
    text += f"Engagement Score: {results['engagement_score']['overall_score']}/100\n\n"
    
    # Variables
    if results['variables']:
        text += f"Variables: {', '.join(results['variables'])}\n\n"
    
    # Policy compliance
    if not results['policy_check']['compliant']:
        text += "⚠️ Compliance Issues:\n"
        for issue in results['policy_check']['issues']:
            text += f"• {issue}\n"
        text += "\n"
    
    # Enhanced variants
    if results['enhanced_variants']:
        text += "🚀 Enhanced Variants:\n"
        for variant in results['enhanced_variants']:
            text += f"\n{variant['name']}:\n{variant['content']}\n"
    
    return text

def download_json(results):
    """Download results as JSON file"""
    # Remove raw template from download to reduce file size
    download_data = results.copy()
    if 'raw_template' in download_data:
        del download_data['raw_template']
    
    json_str = json.dumps(download_data, indent=2, default=str)
    
    st.download_button(
        label="Download JSON",
        data=json_str,
        file_name=f"whatsapp_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

if __name__ == "__main__":
    main()
