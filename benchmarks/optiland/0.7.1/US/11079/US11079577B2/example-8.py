"""Zoom lens, 14 elements, 22.7 to 67.9 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d21, d23, d25
    1: (7.49175, 64.883, 2.2, 20.035, 2.03, 4.601, 7.862, 16.195297),
    2: (16.6667, 10.266, 12.775, 8.462, 3.706, 9.046, 17.178, 23.372369),
    3: (22.4092, 5.946, 27.038, 6.571, 4.816, 14.467, 5.159, 32.674274),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.9596e-06, 3.76748e-09, -5.23494e-12, 1.04782e-14, -4.8216e-18),
    23: (0.0, 6.7632e-06, -8.33082e-09, 3.88079e-11, -7.09278e-14, 0.0),
    24: (0.0, 5.00393e-06, -8.92918e-09, 2.86537e-11, -5.32582e-14, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (250.0, 2.9, 1.74389),  # 1
        (28.0269, 12.424, None),
        (154.1167, 2.1, 1.59349),
        (32.5416, 6.969, 2.00069),
        (61.8764, d5, None),  # 5
        (175.0869, 5.997, 1.816),
        (-52.8034, 1.5, 1.85),
        (-204.9882, 1.0, None),
        (45.286, 1.5, 1.80518),
        (26.6188, 11.527, 1.603),  # 10
        (-76.6492, d11, None),
        (INF, 2.465, None),
        (-64.5009, 1.3, 1.90265),
        (-217.6883, 0.2, None),
        (-214.1041, 1.3, 1.6727),  # 15
        (26.6878, 6.4, 1.80809),
        (502.6822, d17, None),
        (65.6282, 5.0, 1.48749),
        (-65.3105, d19, None),
        (-52.0851, 1.3, 1.84666),  # 20
        (-201.9547, d21, None),
        (185.0, 5.3, 1.58913),
        (-50.5905, d23, None),
        (-27.3977, 1.5, 1.58913),
        (-49.4756, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11079577B2/example-8")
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
lens = build(table, epd=epd, angle=45.52)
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
