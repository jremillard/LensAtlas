"""US7872808B2/embodiment-5: zoom lens, 8 elements, 5.13 to 38.99 mm, f/2.6 to 5.81. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.13, 2.6, 0.66, 21.52, 7.51, 1.41, 1.493686),
    2: (16.93, 3.95, 9.44, 4.79, 12.91, 4.99, 1.503347),
    3: (38.99, 5.81, 19.16, 0.86, 24.75, 4.39, 1.551622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.0257, 2.57307e-06, -5.48547e-08, 1.70269e-09, -1.39215e-11),
    4: (0.0, 1.80934e-04, -2.98911e-06, 6.71609e-09, 6.06367e-12),
    5: (0.0492328, -1.35892e-04, 4.76631e-06, 9.24951e-08, -1.29227e-08),
    6: (0.0, -4.97175e-04, 4.57313e-06, -7.32617e-09, -1.20111e-09),
    7: (0.0, -5.46487e-04, 1.89096e-06, 8.82915e-08, -2.32868e-09),
    9: (-0.00786031, -5.15543e-04, -1.49767e-05, 3.07034e-07, 0.0),
    10: (-9.28821, 1.43436e-04, -5.85147e-06, 5.3954e-07, 0.0),
    14: (-12.2705, -5.55275e-04, -3.57614e-05, 1.26339e-06, -5.48372e-08),
    15: (0.0, -1.1493e-03, -8.90277e-06, 3.21463e-08, -1.26907e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (130.429, 2.42, (1.8352, 53)),  # 1
        (-42.262, 0.05, (1.62524, 25.2)),
        (-92.408, d3, None),
        (-119.469, 0.8, (1.8352, 53)),
        (6.742, 2.52, None),  # 5
        (12.805, 1.79, (2.2326, 16.9)),
        (17.589, d7, None),
        (INF, -0.6, None),  # 8: stop
        (5.695, 1.74, (1.56907, 71.3)),
        (-24.451, 0.1, None),  # 10
        (5.205, 1.03, (1.497, 81.5)),
        (6.718, 0.5, (1.84666, 23.8)),
        (3.686, d13, None),
        (16.461, 1.6, (1.864, 40.6)),
        (68.918, d15, None),  # 15
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7872808B2/embodiment-5")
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
