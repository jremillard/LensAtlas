"""Zoom lens, 9 elements, 25.5 to 49 mm, f/3.99 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17, d19
    1: (23.00371, 3.08299, 8.94177, 33.32364),
    2: (11.77277, 3.08299, 0.76762, 52.72873),
    3: (0.96377, 3.08299, 12.15414, 52.15121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (73.5448, 2.6507, 1.67024),  # 1
        (15.059, 5.85, None),
        (32.6766, 2.3412, 1.79668),
        (22.8175, 4.4493, None),
        (23.5734, 4.0233, 1.73037),  # 5
        (41.2846, d6, None),
        (139.6614, 2.1985, 1.49782),
        (-39.4137, d8, None),
        (INF, 0.1, None),
        (19.7135, 5.0, 1.54813),  # 10
        (-49.1562, 0.9, None),
        (-25.9106, 7.2, 1.75692),
        (25.5963, 1.75, None),
        (-76.4528, 2.7159, 1.59318),
        (-17.1669, 0.7, None),  # 15
        (-73.1646, 2.0333, 1.59318),
        (-35.6707, d17, None),
        (-48.1373, 2.0, 1.64),
        (-65.2859, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715097A/embodiment-5")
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
