# PEPE RUN logo deliverable

[Download the final 512 × 512 PNG](artifacts/pepe-run-logo.png) · [Editable SVG master](artifacts/pepe-run-logo.svg) · [32 × 32 circular-crop preview](artifacts/pepe-run-preview-32.png)

The production PNG is 512 × 512, 8-bit RGB, and fully opaque. Its SHA-256 is `549834b7cc87d485681e3104c3ccbe526e8beac962a04f52096ce2ea092224a5`. The master is a self-contained SVG of editable pixel rectangles. Run `python3 tools/render_logo.py` to render both PNGs from it using only the Python standard library. The preview is 32 × 32 RGBA with transparent corners and a gold circular border. `artifacts/` links to the ordinary files in `deliverables/` because this repository excludes the former directory from Git discovery.

## Source and design

The supplied [immutable reference logo](https://raw.githubusercontent.com/identity-md-launches/goal-3502-build-audit-deploy-pepe/c37a47850e3f6605a39c8b6259248c9424a4e47a/media/logo/logo.png) (SHA-256 `26825c2537fcc83a682f7f5ce7b90a70d9704c5951162e03c524104e6859fa74`) informed the raised eyes, broad grin, green palette, and gold motion marks. A new sprint composition was generated with the OpenAI image tool from that reference. The [generation output](media/source/model-concept.png) is retained for provenance. The final art was sampled to a 128 × 128 pixel grid, remapped to a limited palette, and traced into the editable SVG. The wordmark and slogan read **PEPE RUN** and **RUN. SURVIVE. WIN.**

## Review and rights

Visual inspection at 512px and 32px found a distinct frog silhouette, eyes, grin, and motion marks; no requested visual element is known to be unmet. The slogan is readable at the production size and is intentionally outside the tight circular preview crop. Before public brand use, a human art director or owner should review the final look at actual display sizes.

This package grants no separate license. Rights in the supplied reference have not been independently verified, and the image generation service's terms may apply. Original artwork here does **not** assert copyright, trademark, or other clearance for the **Pepe** name or character association. No website work or legal clearance is claimed.
