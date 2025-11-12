import struct
import plotly.graph_objects as go
import numpy as np
import random

# --- Step 1: Generate Larger Binary File (1000 points) ---

def generate_binary_file(filename="data.bin", num_points=1000):
    """Generates a binary file with random data points."""
    x_data = np.linspace(0, 100, num_points)
    # Create more interesting data with multiple components
    y_data = (np.sin(x_data) * 10 + 
              np.cos(x_data/3) * 5 + 
              np.random.normal(0, 1.5, num_points))
    
    with open(filename, "wb") as f:
        for i in range(num_points):
            f.write(struct.pack("ff", x_data[i], y_data[i]))  # 'ff' for two floats

# Generate binary file with 1000 points
generate_binary_file(num_points=1000)

# --- Step 2: Read and Decode Binary File ---

def read_binary_file(filename="data.bin"):
    """Reads a binary file and decodes the data."""
    x_decoded = []
    y_decoded = []
    with open(filename, "rb") as f:
        while True:
            binary_data = f.read(8)  # 8 bytes for two floats
            if not binary_data:
                break
            x, y = struct.unpack("ff", binary_data)
            x_decoded.append(x)
            y_decoded.append(y)
    return x_decoded, y_decoded

x_decoded, y_decoded = read_binary_file()

# --- Step 3: Enhanced Plotting with Plotly ---

def create_enhanced_plotly_plot(x, y, scale_factor=1.0):
    """Creates an enhanced Plotly plot with custom styling and tooltips."""
    
    # Apply scale factor to data for display
    x_scaled = [val * scale_factor for val in x]
    y_scaled = [val * scale_factor for val in y]
    
    # Create figure
    fig = go.Figure()
    
    # Add main trace with custom styling
    fig.add_trace(go.Scatter(
        x=x_scaled,
        y=y_scaled,
        mode='lines+markers',
        name='Data Series',
        line=dict(color='#636EFA', width=2.5, shape='spline'),
        marker=dict(
            size=8,
            color='#EF553B',
            line=dict(width=1.5, color='#FFFFFF'),
            symbol='circle-open'
        ),
        hovertemplate=(
            "<b>X</b>: %{x:.4f}<br>"
            "<b>Y</b>: %{y:.4f}<br>"
            "<extra></extra>"
        )
    ))
    
    # Add styling elements
    fig.update_layout(
        title={
            'text': "<b>Advanced Data Visualization</b>",
            'y':0.95,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top',
            'font': dict(size=28, family="Arial Black", color='#2A3F5F')
        },
        xaxis_title=f"<b>X Coordinate</b> (scaled ×{scale_factor})",
        yaxis_title=f"<b>Y Coordinate</b> (scaled ×{scale_factor})",
        legend=dict(
            title_text='<b>Data Legend</b>',
            bgcolor='rgba(255,255,255,0.8)',
            bordercolor='#2A3F5F',
            borderwidth=1,
            x=1.02,
            y=1,
            xanchor='left',
            yanchor='top'
        ),
        plot_bgcolor='rgba(245, 246, 249, 1)',
        paper_bgcolor='rgba(255, 255, 255, 0.9)',
        font=dict(family="Arial", size=14, color="#2A3F5F"),
        hoverlabel=dict(
            bgcolor="white",
            font_size=14,
            font_family="Courier New",
            bordercolor="#2A3F5F",
            align="left"
        ),
        margin=dict(l=80, r=80, b=80, t=100, pad=10),
        xaxis=dict(
            showline=True,
            linewidth=2,
            linecolor='#2A3F5F',
            gridcolor='rgba(200, 200, 200, 0.5)',
            mirror=True,
            showspikes=True,
            spikethickness=1,
            spikecolor="#2A3F5F"
        ),
        yaxis=dict(
            showline=True,
            linewidth=2,
            linecolor='#2A3F5F',
            gridcolor='rgba(200, 200, 200, 0.5)',
            mirror=True,
            showspikes=True,
            spikethickness=1,
            spikecolor="#2A3F5F"
        ),
        hovermode="x unified",
        showlegend=True,
        height=700,
        width=1200
    )
    
    # Add range slider for interactive zooming
    fig.update_xaxes(rangeslider_visible=True)
    
    # Add annotations
    fig.add_annotation(
        x=0.5, y=-0.15,
        xref="paper", yref="paper",
        text=f"Data scaled by factor: {scale_factor} | Points: {len(x)}",
        showarrow=False,
        font=dict(size=12, color="gray"),
        bordercolor="#2A3F5F",
        borderwidth=1,
        borderpad=4,
        bgcolor="white"
    )
    
    # Add shapes for visual reference
    fig.update_layout(
        shapes=[
            # Horizontal zero line
            dict(
                type="line",
                yref="y",
                y0=0,
                y1=0,
                xref="paper",
                x0=0,
                x1=1,
                line=dict(color="#2A3F5F", width=1, dash="dot")
            )
        ]
    )
    
    return fig

# Get user input for scale factor
try:
    scale_factor = float(input("Enter scale factor for coordinates (default=1.0): ") or 1.0)
except ValueError:
    scale_factor = 1.0
    print("Invalid input. Using default scale factor of 1.0")

# Create and show enhanced plot
fig = create_enhanced_plotly_plot(x_decoded, y_decoded, scale_factor)
fig.show()   