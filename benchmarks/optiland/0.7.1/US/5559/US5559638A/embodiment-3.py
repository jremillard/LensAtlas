"""Camera lens, 10 elements, 28.35 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (2.325, 1.824, 36.979415),
    2: (0.543, 0.547, 42.185613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.5953e-06, 9.9991e-09, -2.0837e-11, 1.7491e-13),
    17: (0.0, 2.9966e-05, 4.0779e-08, -5.8636e-11, -3.0654e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (53.7486, 2.0612, 1.816),  # 1
        (21.6395, 8.881, None),
        (93.1872, 3.7731, 1.80518),
        (-245.6779, d4, None),
        (80.3218, 1.6552, 1.60311),  # 5
        (25.5832, 6.5382, None),
        (-75.5025, 1.6914, 1.59551),
        (56.713, 0.15, None),
        (31.5499, 7.175, 1.83481),
        (-32.1637, 1.6819, 1.7552),  # 10
        (-94.4425, d11, None),
        (25.9405, 2.9364, 1.7725),
        (46.4368, 6.9646, None),
        (INF, 5.3095, None),
        (-18.8378, 1.7419, 1.7552),  # 15
        (53.8952, 3.9452, 1.6779),
        (-46.0711, 1.7874, None),
        (-914.6193, 5.7503, 1.7725),
        (-22.5627, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559638A/embodiment-3")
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
print(json.dumps(out))
