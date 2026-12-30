"""Zoom lens, 7 elements, 28.86 to 96.87 mm, f/5.8 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (4.19, 9.53, 6.789376),
    2: (10.55, 5.19, 22.30121),
    3: (14.63, 2.39, 50.23447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00016232, -2.365e-06, 7.9432e-08, -7.0944e-09),
    11: (-0.9862, 7.413e-05, 3.3125e-07, -3.6218e-09, 3.6949e-11),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-38.8, 1.18, 1.85415),  # 1
        (-107.3772, 0.15, None),
        (21.4077, 2.6873, 1.51952),
        (-106.9403, d4, None),
        (INF, 1.2, None),  # 5
        (-13.04, 1.8, 1.81028),
        (-324.8862, 4.2929, 1.55069),
        (-12.5111, 0.22, None),
        (54.5595, 3.0, 1.48898),
        (-13.1439, d10, None),  # 10
        (-26.1, 2.5, 1.52745),
        (-34.8496, 3.4945, None),
        (-11.6221, 1.55, 1.77582),
        (-120.4014, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-6")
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
