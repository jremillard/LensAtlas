"""US7158315B2/table-14: zoom lens, 17 elements, 71.4 to 294 mm, f/4.07 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d5, d12, d30
    1: (71.4, 4.07, 2.00494, 29.7003, 51.850967),
    2: (134.91, 4.21, 36.17786, 19.40726, 54.134451),
    3: (294.0, 5.8, 49.70524, 2.0, 80.850842),
}


def rows(d5, d12, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (469.3093, 3.4317, 1.51633),  # 1
        (-469.3093, 15.5565, None),
        (70.6717, 2.5, 1.761821),
        (47.9817, 8.6474, 1.48749),
        (-513.7728, d5, None),  # 5
        (-449.1622, 1.4, 1.772499),
        (121.4673, 1.3256, None),
        (-170.8246, 1.4, 1.772499),
        (25.7253, 4.1467, 1.84666),
        (114.2679, 2.1893, None),  # 10
        (-58.0505, 1.4, 1.772499),
        (427.6062, d12, None),
        (184.6338, 3.0978, 1.740999),
        (-77.4294, 0.2, None),
        (60.532, 6.2886, 1.496999),  # 15
        (-38.0057, 1.4, 1.800999),
        (-2769.6388, 0.2, None),
        (29.4015, 3.3326, 1.603112),
        (65.7395, 7.2941, None),
        (48.4532, 1.3, 1.84666),  # 20
        (28.7258, 4.3311, 1.48749),
        (-116.3213, 1.4, None),
        (INF, 3.6, None),  # 23: stop
        (192.124, 2.6534, 1.805181),
        (-39.8609, 1.2, 1.804398),  # 25
        (36.5, 8.1971, None),
        (74.0134, 3.9109, 1.688931),
        (-49.3643, 1.8413, None),
        (-22.3167, 1.2, 1.772499),
        (-89.5841, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-14")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
