"""Optical disc lens or collimator, 5 elements, 7 mm, f/3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 2.1021

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.18549, 2.56862e-07, -6.65098e-11, 2.26904e-14, -3.70076e-18),
    2: (-0.306469, -5.26739e-07, -2.21018e-10, 5.11199e-14, -9.38383e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.0, 0.7, 1.497),  # 1
    (4.986, 3.64, None),
    (17.143, 1.0, 1.497),
    (-10.027, 4.12, None),
    (INF, 0.5, None),  # 5
    (2411.199, 0.5, 1.92286),
    (17.07, 1.0, 1.72916),
    (-14.486, 0.1, None),
    (17.395, 1.0, 1.72916),
    (-58.599, 4.0, None),  # 10
    (INF, 4.0, 1.5168),
    (INF, 5.39, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10409042B2/embodiment-6")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=17.21)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
