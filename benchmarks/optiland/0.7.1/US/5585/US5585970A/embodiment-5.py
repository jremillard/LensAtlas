"""Zoom lens, 12 elements, 24.696 to 101.855 mm, f/3.67 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21
    1: (52.2024, 1.0, 14.9309, 38.08912),
    2: (16.9518, 5.1699, 7.5126, 56.58425),
    3: (1.0, 9.0763, 1.0, 97.55738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.175e-06, -6.822e-10, -2.754e-13, 4.061e-16),
    19: (0.0, -1.234e-05, -2.421e-08, 6.472e-11, -3.629e-13),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-1605.42, 2.0, 1.835),  # 1
        (32.9109, 6.7004, None),
        (143.971, 2.0, 1.48749),
        (29.5201, 5.9264, 1.84666),
        (53.8745, d5, None),  # 5
        (45.1454, 1.1, 1.84666),
        (25.5773, 4.5801, 1.48749),
        (-123.6291, 0.1, None),
        (30.0545, 3.7065, 1.5168),
        (328.0298, 0.1, None),  # 10
        (34.6513, 2.9698, 1.58313),
        (120.4928, d12, None),
        (INF, 1.5, None),
        (-334.0987, 2.9046, 1.8061),
        (-28.2351, 1.0, 1.5168),  # 15
        (43.1811, 1.6191, None),
        (-54.692, 1.1, 1.81584),
        (136.8433, d18, None),
        (96.9585, 1.2, 1.84666),
        (45.1047, 5.3598, 1.48749),  # 20
        (-39.2857, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585970A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
