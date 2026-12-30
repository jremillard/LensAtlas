"""Zoom lens, 13 elements, 18.4 to 52.003 mm, f/3.61 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d24
    1: (4.60015, 0.80071, 2.13426, 15.05176, 12.554687),
    2: (7.99667, 5.95143, 1.7605, 5.61892, 20.486968),
    3: (13.0009, 26.60461, 3.65797, 1.37201, 26.878867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.1882, 3.23414e-06, -6.04464e-08, 3.00631e-10, -5.96901e-13),
    18: (0.0, 0.000712812, 1.59375e-05, -4.04113e-07, 4.21273e-08),
    19: (0.0, 0.00080344, 1.64331e-05, -4.58692e-07, 4.02611e-08),
}  # fmt: skip


def rows(d3, d9, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (117.0356, 1.2, 1.84666),  # 1
        (55.9729, 5.0, 1.755),
        (-643.8314, d3, None),
        (35.8382, 1.0, 1.90366),
        (14.3439, 7.0, None),  # 5
        (-34.7156, 1.0, 1.8042),
        (-191.4209, 0.1, None),
        (25.5833, 3.8, 1.92286),
        (-101.7184, d9, None),
        (-33.0329, 1.0, 1.8061),  # 10
        (76.6963, d11, None),
        (28.6596, 1.0, 1.8042),
        (321.1835, 0.7, None),
        (11.0584, 2.6, 1.755),
        (-30.7509, 0.6, 1.84666),  # 15
        (34.0209, 1.0, None),
        (INF, 4.3637, None),
        (-213.7328, 1.0, 1.5168),
        (-32.7498, 1.0, None),
        (-18.3365, 4.0, 1.51823),  # 20
        (-4.8697, 1.0, 1.816),
        (-214.8274, 0.1, None),
        (35.1245, 2.0, 1.85026),
        (-88.3809, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/table-4")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=40.53)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
