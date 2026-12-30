"""Zoom lens, 5 elements, 6.168 to 17.098 mm, f/3.44 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.79042, 6.347, 2.177, 0.402),
    2: (2.0383, 3.585, 0.464, 4.877),
    3: (2.40817, 0.5, 1.29, 7.136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00111541, -2.66328e-05, -3.54198e-05, 1.02073e-06),
    4: (0.0, 0.0027486, 7.8174e-05, 2.08549e-05, -2.0603e-06),
    5: (0.0, 0.00628485, 0.000645849, -2.30859e-05, -6.12957e-06),
    6: (0.0, 0.0108449, 0.00200891, -0.000316085, 0.000137724),
    10: (0.0, -0.0144376, 0.00172192, -0.000216804, -5.15958e-06),
    11: (0.0, -0.0162581, 0.00157776, -0.000185613, 8.87265e-08),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-9.0972, 0.6, 1.497),  # 1
        (14.4432, d2, None),
        (2.9945, 1.7574, 1.58913),
        (-10.6544, 0.3, None),
        (-9.2565, 0.978, 1.82184),  # 5
        (-152.3293, 0.8373, None),
        (INF, d7, None),
        (14.3523, 0.6, 1.48749),
        (4.0966, 1.45, None),
        (6.2843, 0.6, 1.607),  # 10
        (6.9666, d11, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-7")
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=31.068)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
