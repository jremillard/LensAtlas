"""US7199940B2/example-7: zoom lens, 16 elements, 7.3 to 74 mm, f/2.9 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d27, d31
    1: (7.3, 2.9, 2.2, 27.4585, 6.3397, 5.5885, 2.2607, 1.000014),
    2: (32.0, 4.4, 22.0532, 6.9401, 1.5162, 18.4195, 7.5, 1.000187),
    3: (74.0, 5.8, 30.5865, 2.4, 1.3, 34.5624, 4.3401, 1.000347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1, -2.0162e-05, -4.4138e-07, 5.9139e-09, -1.1983e-10),
    20: (0.0, -1.1033e-04, -3.305e-07, 6.1431e-09, -1.0856e-10),
}  # fmt: skip


def rows(d5, d12, d19, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (91.6356, 1.2, (1.84666, 23.78)),  # 1
        (43.7716, 7.1, (1.788, 47.38)),
        (747.0564, 0.1, None),
        (38.7003, 4.3, (1.497, 81.61)),
        (157.8453, d5, None),  # 5
        (-18910.916, 2.2, (1.77377, 47.18)),
        (9.0966, 6.1, None),
        (-25.106, 0.9, (1.7725, 49.61)),
        (14.6234, 2.5, (1.7552, 27.51)),
        (42.2604, 0.1, None),  # 10
        (25.5677, 2.9, (1.84666, 23.78)),
        (-321.7062, d12, None),
        (41.3021, 0.9, (1.85026, 32.35)),
        (21.8613, 2.55, (1.497, 81.61)),
        (-27.2167, 1.2, None),  # 15
        (INF, 1.2, None),  # 16: stop
        (12.2623, 3.7, (1.60738, 56.82)),
        (-14.9954, 0.9, (1.7432, 49.32)),
        (19.6395, d19, None),
        (22.6189, 3.5, (1.60602, 57.44)),  # 20
        (-18.2518, 0.6, None),
        (28.7503, 2.9, (1.48749, 70.24)),
        (-26.2714, 1.0, (1.8044, 39.59)),
        (12.57, d24, None),
        (18.6304, 3.4, (1.755, 52.32)),  # 25
        (-181.4509, 0.9, (1.84666, 23.78)),
        (66.472, d27, None),
        (INF, 1.72, (1.5168, 64.2)),
        (INF, 1.441, None),
        (INF, 0.5, (1.5168, 64.2)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7199940B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
