"""Zoom lens, 9 elements, 20.6 to 48.5 mm, f/3.57 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.94  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (INF, 21.471, 2.745, 7.153, 20.834),
    2: (INF, 7.605, 4.607, 5.291, 30.759),
    3: (INF, 1.5, 6.604, 3.293, 40.73),
    4: (200.0, 24.827, 2.745, 7.153, 20.834),
    5: (200.0, 10.962, 4.607, 5.291, 30.759),
    6: (200.0, 4.856, 6.604, 3.293, 40.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (3.2, 8.325631e-05, 2.758356e-07, 6.011031e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (38.815, 1.22, 1.7433),  # 1
        (14.071, 6.33, None),
        (-59.574, 1.1, 1.56883),
        (59.574, 0.1, None),
        (26.665, 2.1, 1.92286),  # 5
        (51.016, d6, None),
        (22.772, 2.35, 1.48749),
        (-35.813, 0.91, None),
        (19.836, 3.0, 1.70154),
        (-31.529, 0.65, 1.84666),  # 10
        (41.101, 2.1, None),
        (INF, d12, None),
        (-36.801, 0.9, 1.497),
        (36.801, d14, None),
        (50.382, 2.8, 1.58913),  # 15
        (-20.289, 1.16, None),
        (-15.495, 1.4, 1.58144),
        (-32.678, d18, None),
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462444B2/table-5")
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
