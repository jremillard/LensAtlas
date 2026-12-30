"""Wide-angle lens, 13 elements, 20.442 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d19, d23
    1: (INF, 3.623, 37.981),
    2: (190.032, 1.252, 40.406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, 3.994e-05, -4.918e-08, 1.319e-09, -7.495e-12),
}  # fmt: skip


def rows(d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.995, 5.0, 1.5186),  # 1
        (95.859, 0.1, None),
        (23.281, 1.4, 1.80458),
        (10.195, 5.0, None),
        (36.935, 1.2, 1.713),  # 5
        (12.047, 3.2, None),
        (146.392, 3.2, 1.80458),
        (-56.052, 1.3, 1.7481),
        (10.566, 5.0, 1.6727),
        (-35.743, 0.1, None),  # 10
        (39.235, 3.3, 1.6727),
        (597.045, 1.5, None),
        (-36.762, 3.2, 1.58267),
        (-14.665, 2.6, None),
        (-32.15, 3.5, 1.77279),  # 15
        (-10.048, 1.1, 1.79504),
        (52.115, 1.0, None),
        (59.969, 3.0, 1.5186),
        (-20.708, d19, None),
        (-50.0, 1.2, 1.49108),  # 20
        (-50.0, 1.2, None),
        (-38.396, 4.0, 1.5186),
        (-17.634, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4957355A/embodiment-1")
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
