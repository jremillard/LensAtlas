"""Camera lens, 3 elements, 24 to 45.12 mm, f/5.77 to 10.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (18.1643, 5.148377),
    2: (13.6239, 15.866161),
    3: (10.9392, 27.780609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0, -0.000163732, 1.03219e-05, -1.70214e-07, -1.96464e-09),
    2: (10.219621, 0.000394513, 5.30096e-05, -8.48237e-07, 1.46276e-07),
    3: (-17.66172, 0.000222429, 4.08539e-05, 3.39004e-07, 1.35825e-07),
    4: (-0.13992, -5.94858e-05, 1.05096e-05, -4.8919e-07, 1.34211e-07),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-17.0045, 3.26454, 1.747509),  # 1
        (76.7339, 1.32593, None),
        (23.8927, 3.0, 1.487),
        (-6.99216, d4, None),
        (-11.8156, 1.0, 1.62),  # 5
        (-280.601, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-1")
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
