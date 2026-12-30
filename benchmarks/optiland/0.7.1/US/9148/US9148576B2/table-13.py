"""Zoom lens, 17 elements, 10.31 to 100.6 mm, f/3.657 to 5.799. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d6, d15, d22, d26, d30
    1: (0.931, 19.0512, 1.9788, 7.0763, 0.0),
    2: (19.959, 4.6009, 3.7822, 5.2729, 13.7884),
    3: (33.2042, 1.623, 0.512, 8.5431, 20.145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.8115e-06, -3.53409e-07, 2.30973e-09, -1.22024e-11),
    17: (0.0, -0.00012866, 1.17974e-06, -4.72888e-08, -2.76128e-09),
    18: (0.0, 0.000439407, 1.3355e-06, -1.82741e-07, 0.0),
    26: (0.0, -2.01216e-05, -1.1369e-06, 1.04261e-07, -2.22909e-09),
}  # fmt: skip


def rows(d6, d15, d22, d26, d30):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (64.9819, 1.3, 1.90366),  # 1
        (36.3975, 0.01, 1.56732),
        (36.3975, 6.66, 1.497),
        (-1186.1757, 0.2, None),
        (34.2934, 4.2232, 1.618),  # 5
        (162.5347, d6, None),
        (33.6698, 0.2, 1.5146),
        (36.8067, 0.8, 1.91082),
        (8.1262, 4.0531, None),
        (-29.8667, 0.65, 1.91082),  # 10
        (20.0064, 0.4, None),
        (15.8824, 2.9802, 1.92286),
        (-31.7119, 0.7663, None),
        (-16.6818, 0.6, 1.7725),
        (-54.0405, d15, None),  # 15
        (INF, 1.2, None),
        (9.0025, 3.233, 1.58313),
        (-17.0238, 0.46, None),
        (-52.233, 0.5, 1.90366),
        (12.6447, 1.5345, None),  # 20
        (46.2818, 2.9182, 1.59282),
        (-9.5695, d22, None),
        (100.3805, 1.2, 1.80518),
        (-28.6956, 0.01, 1.56732),
        (-28.6956, 0.6, 1.80139),  # 25
        (19.702, d26, None),
        (-10.7494, 0.63, 1.80518),
        (-17.3803, 0.2, None),
        (-4854.1028, 2.1691, 1.48749),
        (-20.5041, d30, None),  # 30
        (INF, 9.8, None),
        (INF, 2.8, 1.5168),
        (INF, 1.0, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9148576B2/table-13")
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
