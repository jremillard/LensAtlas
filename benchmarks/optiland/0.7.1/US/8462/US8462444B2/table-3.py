"""Zoom lens, 9 elements, 20.62 to 48.52 mm, f/3.57 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (INF, 16.8337, 2.48847, 5.02005, 20.78755),
    2: (INF, 7.30837, 3.95412, 3.5544, 29.56902),
    3: (INF, 1.29865, 6.00847, 1.50005, 42.47601),
    4: (190.0, 19.61625, 2.48847, 5.02005, 20.78755),
    5: (190.0, 10.09092, 3.95412, 3.5544, 29.56902),
    6: (190.0, 4.0812, 6.00847, 1.50005, 42.47601),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -2.68622e-06, 1.24533e-08, -4.00652e-10),
    16: (0.0, 9.85382e-05, 2.1736e-07, 2.88136e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (47.872, 1.2, 1.7433),  # 1
        (13.278, 5.69, None),
        (-76.899, 1.2, 1.5247),
        (41.986, 0.41, None),
        (25.238, 2.4, 1.92286),  # 5
        (50.466, d6, None),
        (20.2, 2.48, 1.48749),
        (-44.102, 1.1, None),
        (INF, 0.51, None),
        (16.097, 3.72, 1.63854),  # 10
        (-71.172, 1.2, 1.84666),
        (29.017, d12, None),
        (-42.241, 0.7, 1.497),
        (53.851, d14, None),
        (28.689, 3.5, 1.5247),  # 15
        (-25.156, 1.49, None),
        (-19.952, 1.1, 1.58913),
        (-72.065, d18, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462444B2/table-3")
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
