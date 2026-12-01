#!/usr/bin/env python3
"""
Generate the featured image (1200x630px PNG) for the kagent blog post.

Design:
  - Dark Kubernetes / cloud-native gradient background (#0d131f -> #1a263f) with grid dots
  - Terminal window showing declarative CRD / kagent execution
  - Title "kagent: AI Agents Native on Kubernetes", subtitle "Control Plane, Sandboxing & MCP Governance via CRDs"
  - EF-TECH branding
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1200, 630

def find_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Try to find a suitable monospace font on the system."""
    candidates = []
    if bold:
        candidates = [
            "/System/Library/Fonts/Supplemental/SFNSMono-Bold.otf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
            "/usr/share/fonts/truetype/ubuntu/UbuntuMono-B.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
        ]
    candidates += [
        "/System/Library/Fonts/Supplemental/SFNSMono-Regular.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/ubuntu/UbuntuMono-R.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()

def draw_terminal_window(draw: ImageDraw, x: int, y: int, w: int, h: int) -> None:
    """Draw a terminal window with a title bar."""
    shadow_offset = 4
    draw.rounded_rectangle(
        [x + shadow_offset, y + shadow_offset, x + w + shadow_offset, y + h + shadow_offset],
        radius=12, fill=(0, 0, 0, 80)
    )
    draw.rounded_rectangle(
        [x, y, x + w, y + h], radius=10, fill=(18, 24, 40)
    )
    draw.rounded_rectangle(
        [x, y, x + w, y + 42], radius=10, fill=(28, 38, 60)
    )
    draw.rectangle([x, y + 32, x + w, y + 42], fill=(28, 38, 60))
    for cx, color in [(x + 20, (255, 95, 87)), (x + 46, (255, 189, 46)), (x + 72, (39, 201, 63))]:
        draw.ellipse([cx, y + 14, cx + 14, y + 28], fill=color)
    font_title = find_font(15)
    draw.text((x + w // 2, y + 21), "kubectl — kagent control plane", fill=(170, 190, 225),
              font=font_title, anchor="mm")

def create_featured_image(output_path: str) -> None:
    img = Image.new("RGBA", (WIDTH, HEIGHT), (13, 19, 31, 255))
    draw = ImageDraw.Draw(img)

    top = (13, 19, 31)
    bottom = (26, 40, 66)
    for i in range(HEIGHT):
        t = i / HEIGHT
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        draw.line([(0, i), (WIDTH, i)], fill=(r, g, b, 255))

    for x in range(0, WIDTH, 30):
        for y in range(0, HEIGHT, 30):
            draw.point((x, y), fill=(60, 90, 140, 70))

    tw, th = 960, 360
    tx, ty = (WIDTH - tw) // 2, 30
    draw_terminal_window(draw, tx, ty, tw, th)

    font_cmd = find_font(15, bold=True)
    font_out = find_font(14)
    font_code = find_font(13)

    prompt_x = tx + 30
    line_y = ty + 56

    draw.text((prompt_x, line_y), "$", fill=(82, 200, 100), font=font_cmd)
    draw.text((prompt_x + 20, line_y), " kubectl apply -f agent.yaml", fill=(240, 245, 255), font=font_cmd)
    line_y += 24

    for line, color in [
        ("apiVersion: kagent.dev/v1alpha1 | kind: Agent", (130, 180, 255)),
        ("metadata: name: sre-investigator, namespace: agents", (160, 200, 255)),
        ("spec.runtime: gVisor sandbox | spec.engine: Google ADK", (200, 220, 255)),
        ("tools: [k8s-mcp, istio-mcp, prometheus-mcp] (CRDs bound)", (100, 220, 180)),
        ("agent/sre-investigator configured: sandbox standby (wake < 150ms)", (245, 200, 90)),
        ("$ kubectl get agents -n agents", (240, 245, 255)),
        ("NAME               STATUS    WAKE_LATENCY   ENGINE       SANDBOX", (140, 160, 190)),
        ("sre-investigator   Ready     142ms          Google ADK   gVisor", (100, 230, 160)),
        ("deploy-reviewer    Sleeping  148ms          LangGraph    microVM", (100, 230, 160)),
    ]:
        if line.startswith("$"):
            draw.text((prompt_x, line_y), "$", fill=(82, 200, 100), font=font_cmd)
            draw.text((prompt_x + 20, line_y), line[1:], fill=color, font=font_cmd)
        else:
            draw.text((prompt_x, line_y), line, fill=color, font=font_code)
        line_y += 22

    title_font = find_font(44, bold=True)
    draw.text((WIDTH // 2, ty + th + 66), "kagent: AI Agents Native on Kubernetes",
              fill=(255, 255, 255), font=title_font, anchor="mm")

    subtitle_font = find_font(23, bold=True)
    draw.text((WIDTH // 2, ty + th + 116), "Control Plane, Sandboxing & MCP Governance via CRDs",
              fill=(90, 180, 255), font=subtitle_font, anchor="mm")

    info_font = find_font(15)
    draw.text((WIDTH // 2, ty + th + 154), "Kubernetes CRDs  ·  Agent Substrate Sandboxing  ·  MCP & A2A Protocols",
              fill=(145, 165, 195), font=info_font, anchor="mm")

    brand_font = find_font(14, bold=True)
    draw.text((WIDTH - 30, HEIGHT - 20), "EF-TECH", fill=(110, 130, 170), font=brand_font, anchor="rs")

    final = Image.new("RGB", (WIDTH, HEIGHT), (13, 19, 31))
    final.paste(img, mask=img.split()[3])
    final.save(output_path, "PNG")
    print(f"Image saved to {output_path} ({WIDTH}x{HEIGHT})")

if __name__ == "__main__":
    output = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cover.png")
    create_featured_image(output)
