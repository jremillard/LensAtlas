"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.4 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (8.6, 9.999211),
    2: (5.67, 21.268615),
    3: (3.66, 35.84191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.2927814e-05, 6.9987984e-07, -6.8925287e-08, 2.3745056e-09),
    10: (0.0, 7.2478854e-05, 1.8865377e-07, 5.4614578e-09, 0.0),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (14.554, 1.91, 1.48749),  # 1
        (30.328, 1.36, None),
        (-14.876, 1.39, 1.834),
        (-57.405, 1.65, None),
        (-92.253, 2.27, 1.58913),  # 5
        (-16.453, 0.1, None),
        (73.857, 2.86, 1.51454),
        (-7.967, 1.49, 1.834),
        (-12.334, d9, None),
        (-33.816, 2.68, 1.58547),  # 10
        (-16.114, 1.89, None),
        (-12.069, 1.33, 1.48749),
        (-37.534, 2.95, None),
        (-10.954, 1.42, 1.83481),
        (-32.374, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278699A/example-3")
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
