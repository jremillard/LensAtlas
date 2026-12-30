"""Zoom lens, 10 elements, 30.801 to 78.509 mm, f/4.1 to 10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.1095, 4.200633),
    2: (5.3986, 22.25231),
    3: (1.4901, 49.040598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -5.153e-06, 8.831e-08, -5.498e-10, 8.733e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.531, 2.3, 1.6968),  # 1
        (31.351, 2.5, None),
        (-24.151, 1.6, 1.80411),
        (69.66, 2.0, None),
        (180.336, 1.1, 1.78797),  # 5
        (10.019, 4.1, 1.65844),
        (-38.949, 0.2, None),
        (21.184, 4.0, 1.51454),
        (-10.439, 1.1, 1.79504),
        (-15.939, 2.65, None),  # 10
        (INF, 1.2, 1.72825),
        (-95.401, d12, None),
        (-22.986, 3.3, 1.77279),
        (-13.394, 2.5, None),
        (-11.549, 1.2, 1.84042),  # 15
        (-27.441, 2.6, None),
        (-15.95, 1.3, 1.62041),
        (-68.571, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-11")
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
