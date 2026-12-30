"""Zoom lens, 17 elements, 17.55 to 82.51 mm, f/4.1 to 4.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d25, d31
    1: (2.15, 12.92, 4.71, 1.0, 9.25, 38.422021),
    2: (15.83, 5.91, 3.64, 5.37, 4.89, 46.076067),
    3: (30.27, 1.83, 2.35, 8.77, 1.48, 50.249238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-0.125893, 9.25532e-06, -3.95378e-10, -2.816e-12, -3.43647e-13),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (110.199, 1.5, 1.84666),  # 1
        (45.988, 7.95, 1.712995),
        (579.052, 0.12, None),
        (44.008, 5.3, 1.772499),
        (122.296, d5, None),  # 5
        (115.056, 1.2, 1.772499),
        (10.499, 5.07, None),
        (-126.527, 1.0, 1.882997),
        (24.408, 0.15, None),
        (16.369, 6.5, 1.761821),  # 10
        (-25.012, 0.11, None),
        (-23.378, 1.0, 1.804),
        (53.261, d13, None),
        (INF, d14, None),
        (49.724, 0.8, 1.804),  # 15
        (14.06, 3.5, 1.48749),
        (-43.1, 0.15, None),
        (21.634, 4.2, 1.48749),
        (-16.072, 0.9, 1.84666),
        (-19.909, d20, None),  # 20
        (-44.276, 2.0, 1.84666),
        (-16.791, 0.8, 1.72342),
        (108.148, 7.59, None),
        (-17.279, 1.2, 1.48749),
        (-32.589, d25, None),  # 25
        (52.525, 7.5, 1.583126),
        (-21.652, 0.15, None),
        (-73.657, 4.2, 1.48749),
        (-24.96, 0.91, None),
        (-19.074, 1.3, 1.84666),  # 30
        (-40.536, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7196853B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
