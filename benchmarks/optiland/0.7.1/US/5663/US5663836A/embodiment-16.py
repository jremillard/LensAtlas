"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.58. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (33.731, 34.0),
    2: (14.62, 45.6),
    3: (2.568, 63.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.4388, 1.5423e-07, 3.4968e-08, -9.141e-12),
    4: (-0.0025, 1.8902e-06, -3.7451e-08, 8.3311e-11),
    11: (0.0, -9.498e-05, -5.0074e-07, -6.2729e-09),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (88.798, 1.8, 1.7725),  # 1
        (15.707, 6.6, None),
        (23.587, 3.8, 1.7552),
        (42.595, d4, None),
        (INF, 1.0, None),  # 5
        (14.371, 4.23, 1.57444),
        (-26.533, 1.5, 1.71736),
        (68.286, 2.37, None),
        (34.993, 6.76, 1.6223),
        (-163.71, 3.83, None),  # 10
        (-25.291, 1.8, 1.72916),
        (-170.721, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-16")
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
