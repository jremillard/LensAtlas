"""Zoom lens, 5 elements, 28 to 70 mm, f/4.6 to 7.56. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10
    1: (34.954, 34.988933),
    2: (15.359, 46.263914),
    3: (3.001, 64.040942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3663, -1.1938e-06, 6.511e-09, -8.638e-11, 0.0),
    6: (-0.0767, 4.1782e-06, 1.6006e-07, -2.3806e-09, 3.6353e-11),
    9: (18.6285, -8.7703e-05, -5.0475e-07, -9.9444e-09, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (154.907, 1.8, 1.8044),  # 1
        (15.748, 5.0, None),
        (24.053, 4.2, 1.78472),
        (61.355, d4, None),
        (INF, 1.0, None),  # 5
        (13.459, 5.92, 1.58913),
        (-15.04, 1.5, 1.6668),
        (-204.731, 6.65, None),
        (-38.795, 1.8, 1.6779),
        (182.517, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-8")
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
