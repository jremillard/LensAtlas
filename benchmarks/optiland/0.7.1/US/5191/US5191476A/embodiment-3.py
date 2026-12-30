"""Zoom lens, 13 elements, 35.996 to 102 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (3.8115, 19.5387, 21.0986, 38.118158),
    2: (15.897, 11.6067, 18.2634, 47.786112),
    3: (26.6032, 4.0902, 16.2417, 56.349997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.056e-06, 1.251e-08, -8.668e-11, 2.457e-13),
    22: (0.0, -4.476e-06, 1.07e-08, -4.857e-11, 1.316e-13),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (146.457, 2.5, 1.86074),  # 1
        (73.024, 11.5, 1.5168),
        (-189.533, 0.1, None),
        (44.101, 8.5, 1.62041),
        (106.011, d5, None),  # 5
        (103.749, 1.5, 1.77279),
        (18.09, 6.5, None),
        (-26.398, 1.5, 1.79668),
        (125.417, 0.2, None),
        (48.765, 9.0, 1.69911),  # 10
        (-15.829, 1.5, 1.84042),
        (-69.654, d12, None),
        (83.09, 4.5, 1.5168),
        (-73.258, 0.2, None),
        (38.601, 11.0, 1.51823),  # 15
        (-29.849, 2.0, 1.86074),
        (-138.715, d17, None),
        (60.854, 6.0, 1.79631),
        (-91.396, 0.1, None),
        (72.68, 5.0, 1.51823),  # 20
        (-61.765, 3.5, None),
        (-35.691, 2.0, 1.90265),
        (105.287, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191476A/embodiment-3")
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
