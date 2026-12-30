"""Zoom lens, 19 elements, 28.8734 to 101.8139 mm, f/4.0979 to 4.1371. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d30
    1: (3.8463, 18.2661, 7.2468, 36.8313),
    2: (16.964, 7.743, 2.3605, 52.5564),
    3: (40.6476, 0.5043, 0.5, 69.8694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.145e-05, -1.48891e-08, 1.33519e-10, -5.07198e-13, 9.51179e-16),
    14: (0.0, -6.02882e-06, -2.28893e-08, 1.67325e-10, -6.47292e-13, 0.0),
    28: (0.0, -2.18758e-05, -5.11023e-08, 1.62336e-10, -1.56674e-12, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d30):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (61.5786, 0.8, 1.92286),  # 1
        (52.051, 5.7399, 1.497),
        (106.4012, 0.2, None),
        (63.0821, 4.9356, 1.59282),
        (153.2269, d5, None),  # 5
        (155.9684, 0.3, 1.5146),
        (83.7613, 1.0, 1.72916),
        (17.199, 6.6068, None),
        (-61.2404, 0.8, 1.56883),
        (17.1285, 9.0362, 1.64769),  # 10
        (-49.9502, 2.2606, None),
        (-19.4312, 0.8, 1.72916),
        (-36.8713, 0.2, 1.5146),
        (-36.8713, d14, None),
        (INF, 1.0, None),  # 15
        (65.5383, 0.5, 1.94595),
        (39.3437, 7.4492, 1.59349),
        (-18.5719, 0.8, 1.8042),
        (-74.4273, 0.2, None),
        (126.2989, 1.8161, 1.94595),  # 20
        (-303.2145, d21, None),
        (32.3007, 9.3998, 1.59282),
        (-30.0473, 0.8, 2.001),
        (-46.6951, 0.6219, None),
        (30.0832, 1.5814, 1.7725),  # 25
        (14.2447, 6.1504, 1.497),
        (27.1131, 4.2811, None),
        (-75.1949, 0.2, 1.5146),
        (-59.0799, 1.0, 1.48749),
        (-108.1864, d30, None),  # 30
        (INF, 2.0, 1.5168),
        (INF, 1.0, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606044B2/table-10")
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
