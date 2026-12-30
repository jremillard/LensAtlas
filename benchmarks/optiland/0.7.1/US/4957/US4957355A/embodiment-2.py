"""Wide-angle lens, 14 elements, 20.537 mm, f/2.89. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d20, d25
    1: (INF, 3.377, 38.596),
    2: (190.63, 1.041, 40.932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -2.279e-05, 2.28e-09, -1.096e-09, 6.201e-12),
}  # fmt: skip


def rows(d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (40.684, 5.35, 1.48749),  # 1
        (134.136, 0.1, None),
        (25.122, 1.5, 1.79504),
        (10.858, 5.35, None),
        (38.293, 1.3, 1.67025),  # 5
        (12.48, 3.2, None),
        (251.347, 2.15, 1.80458),
        (-100.595, 0.55, None),
        (-375.019, 1.4, 1.7481),
        (13.494, 5.35, 1.6727),  # 10
        (-51.75, 0.1, None),
        (40.944, 3.5, 1.6727),
        (606.477, 1.1, None),
        (-26.965, 3.4, 1.59507),
        (-15.776, 2.7, None),  # 15
        (-37.264, 3.75, 1.78797),
        (-16.451, 1.2, 1.7847),
        (98.285, 1.05, None),
        (174.298, 3.2, 1.50137),
        (-19.483, d20, None),  # 20
        (-80.075, 1.8, 1.49108),
        (-80.074, 1.255, None),
        (-73.455, 6.0, 1.6968),
        (-14.371, 1.6, 1.71736),
        (-26.293, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
