"""Zoom lens, 22 elements, 28.865 to 242.4539 mm, f/3.642 to 6.4024. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d21, d27, d30, d35, d37
    1: (0.5, 22.1569, 3.859, 10.2726, 3.0322, 14.4998, 1.18),
    2: (16.0823, 10.7578, 1.4413, 11.9414, 10.053, 21.1339, 1.3),
    3: (61.0487, 0.5, 0.5, 1.968, 26.2569, 36.3829, 1.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.1203e-07, -9.06727e-10, 5.27511e-11, -3.01346e-13, 7.51711e-16),
    14: (0.0, -1.02028e-05, 1.27579e-09, -3.94385e-11, 3.62949e-13, 0.0),
    28: (0.0, 3.02125e-06, -9.74046e-09, 2.70498e-10, 9.5323e-13, 0.0),
    33: (0.0, 3.1682e-05, 3.45788e-08, 1.99525e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d27, d30, d35, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (100.4579, 0.8, 1.95375),  # 1
        (66.8659, 7.3416, 1.497),
        (-1666.2433, 0.2, None),
        (65.8322, 5.9217, 1.497),
        (394.4123, d5, None),  # 5
        (69.4585, 0.3, 1.5146),
        (73.4628, 1.0, 1.7725),
        (16.4815, 5.4291, None),
        (-93.7897, 0.9783, 1.72916),
        (16.2161, 5.6605, 1.85026),  # 10
        (-100.1948, 2.6676, None),
        (-21.6951, 0.8, 1.72916),
        (-51.0141, 0.2, 1.5146),
        (-51.0141, d14, None),
        (INF, 1.0, None),  # 15
        (29.8573, 1.7947, 1.95375),
        (16.1176, 5.9606, 1.497),
        (-15.4872, 0.8, 1.72916),
        (-47.3489, 0.2, None),
        (24.9365, 3.9724, 1.85478),  # 20
        (52.7373, d21, None),
        (130.4876, 4.6774, 1.5168),
        (-19.0049, 0.8, 1.90366),
        (-26.5862, 0.2, None),
        (36.4956, 0.8, 2.001),  # 25
        (12.7731, 6.1377, 1.62004),
        (-115.2758, d27, None),
        (149.0328, 0.2, 1.5146),
        (146.8651, 0.8, 1.497),
        (22.5604, d30, None),  # 30
        (88.983, 4.488, 1.59551),
        (-37.9873, 5.5139, None),
        (-17.5192, 0.2, 1.5146),
        (-20.0556, 1.0, 1.72916),
        (-98.4064, d35, None),  # 35
        (INF, 2.5, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606044B2/table-25")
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
