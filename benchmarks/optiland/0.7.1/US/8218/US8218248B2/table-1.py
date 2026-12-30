"""Zoom lens, 6 elements, 5.15 to 19.47 mm, f/2.54 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (12.909, 4.716, 2.362),
    2: (4.057, 11.588, 1.869),
    3: (0.905, 19.732, 1.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00018783, 8.6286e-06, -1.30672e-07, 7.55737e-10),
    2: (-0.8663, 6.1157e-05, 1.09422e-05, 1.46163e-07, -1.54219e-09),
    5: (-1.6021, -5.73907e-05, -4.01781e-05, 3.53686e-06, -2.92845e-07),
    6: (0.0, 0.0002471, -2.64053e-05, 4.45908e-06, -3.24964e-07),
    12: (0.0, 0.000238895, -6.49482e-06, 2.94399e-07, -6.11437e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (89.969, 1.0, 1.8047),  # 1
        (5.74, 2.12, None),
        (8.727, 1.5, 1.94595),
        (13.609, d4, None),
        (5.968, 1.491, 1.58913),  # 5
        (-24.543, 0.317, None),
        (8.168, 1.54, 1.883),
        (-6.318, 0.41, 1.69895),
        (3.42, 0.846, None),
        (INF, d10, None),  # 10
        (34.965, 1.6, 1.77377),
        (-16.683, d12, None),
        (INF, 0.8, 1.5168),
        (INF, 0.7, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8218248B2/table-1")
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
