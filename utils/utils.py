import json
from IPython.display import display, HTML

def render_result_as_html(result):
    def format_key(key):
        # Convert snake_case or camelCase to Title Case
        return key.replace('_', ' ').replace('-', ' ').title()

    html = """
    <style>
    body, .summary-section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, 'Liberation Sans', sans-serif; }
    .summary-section {
      margin-bottom: 34px;
      border-radius: 12px;
      background: linear-gradient(90deg, #f2f6fc 60%, #e9eef8 100%);
      box-shadow: 0 4px 20px 0 rgba(32,42,68,0.08), 0 1.5px 6px 0 rgba(32,42,68,0.11);
      padding: 30px;
      border: 1px solid #e2e7f2;
      transition: box-shadow 0.2s;
    }
    .summary-section:hover {
      box-shadow: 0 8px 30px 0 rgba(32,42,68,0.16), 0 2px 8px 0 rgba(32,42,68,0.10);
    }
    .summary-header {
      font-size: 1.28rem;
      font-weight: 700;
      color: #203263;
      letter-spacing: 0.03em;
      margin-bottom: 12px;
      padding-bottom: 2px;
      border-left: 4px solid #437cfb;
      padding-left: 9px;
      background: linear-gradient(to right, #f0f3ff 85%, transparent 100%);
    }
    .summary-content {
      color: #293047;
      font-size: 1.08rem;
      margin-left: 10px;
      line-height: 1.7;
    }
    .summary-list {
      margin-top: 8px;
      margin-bottom: 0;
      padding-left: 22px;
      list-style-type: disc;
    }
    .summary-list li {
      margin: 3px 0 9px 0;
      padding-left: 1px;
    }
    .json-key {
      font-weight: 600;
      color: #3556ac;
      margin-right: 8px;
      letter-spacing: 0.01em;
    }
    pre {
      background: #f4f6fa;
      color: #2a364d;
      padding: 13px 14px;
      border-radius: 8px;
      font-size: 1.04em;
      border: 1px solid #e0e5ed;
      box-shadow: 0 2px 8px #e1e4ef;
      margin-bottom: 18px;
    }
    /* Light divider lines between summary sections */
    .summary-section + .summary-section {
      border-top: 1px solid #e6eafb;
    }
    </style>
    """

    def render_section(key, value):
        if value is None:
            # Skip keys with null (None) value
            return ""
        if isinstance(value, dict):
            nested_html = ""
            for subkey, subval in value.items():
                section_html = render_section(subkey, subval)
                if section_html:  # Only append if not empty (i.e., not null)
                    nested_html += section_html
            # If the entire dict is empty (all-key null), avoid displaying header
            if not nested_html:
                return ""
            return f"""
            <div class='summary-section'>
                <div class='summary-header'>{format_key(key)}</div>
                <div class='summary-content'>{nested_html}</div>
            </div>
            """
        elif isinstance(value, list):
            # Only display non-empty list or with at least one non-null item
            items_html = ""
            for item in value:
                if isinstance(item, (dict, list)):
                    rendered = render_section('', item)
                    if rendered:
                        items_html += f"<li>{rendered}</li>"
                else:
                    if item is not None:
                        items_html += f"<li>{item}</li>"
            if not items_html:
                return ""
            nested_html = f"<ul class='summary-list'>{items_html}</ul>"
            return f"""
            <div class='summary-section' style="margin: 0; box-shadow:none; background:none; padding:0;">
                {'<div class="summary-header">' + format_key(key) + '</div>' if key else ''}
                <div class='summary-content'>{nested_html}</div>
            </div>
            """
        else:
            # Only display if not None
            return f"""
            <div class='summary-section' style="margin:0; box-shadow:none; background:none; padding:0;">
                <span class="json-key">{format_key(key) if key else ''}</span>
                <span class="summary-content">{value}</span>
            </div>
            """

    for key, value in result.items():
        rendered = render_section(key, value)
        if rendered:
            html += rendered

    # display(HTML(html))
    return html