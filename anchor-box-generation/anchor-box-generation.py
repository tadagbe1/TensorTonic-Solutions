def generate_anchors(feature_size: int, image_size: float, scales: list[float], aspect_ratios: list[float]) -> list[list[float]]:
    """
    Returns a list of [x1, y1, x2, y2] anchor boxes.
    """
    # Write code here
    stride = image_size / feature_size
    center_coords = [[(j+0.5)*stride, (i+0.5)*stride] for i in range(feature_size) for j in range(feature_size) ]
    width_height = [[s*(r**0.5), s/(r**0.5)] for s in scales for r in aspect_ratios]
    anchors = [[cx - w/2, cy - h/2, cx + w/2, cy + h/2] for cx, cy in center_coords for w, h in width_height]

    return anchors
    
    