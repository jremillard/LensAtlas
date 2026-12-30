"""Zoom lens, 10 elements, 18 to 55.998 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d20
    1: (5.07042, 0.5, 15.182, 3.217, 8.094, 12.0, 1.000327),
    2: (7.9375, 9.118, 6.694, 4.878, 6.434, 20.404, 1.000204),
    3: (12.3073, 22.2, 1.933, 8.737, 2.575, 28.549, 0.997012),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.99911e-05, -7.41608e-07, 1.28111e-08),
    11: (0.0, 5.3765e-05, -6.96376e-07, 1.63874e-08),
    15: (0.0, -8.91337e-05, -1.25301e-06, -1.27467e-08),
    16: (0.0, -8.99199e-05, -1.40522e-06, -8.90861e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (41.791, 2.2, 1.84666),  # 1
        (27.463, 6.97, 1.8042),
        (116.494, d3, None),
        (50.736, 1.2, 1.83481),
        (10.693, 8.256, None),  # 5
        (-40.325, 0.8, 1.48749),
        (14.459, 4.306, 1.90366),
        (48.408, d8, None),
        (INF, 1.0, None),
        (11.911, 3.827, 1.58313),  # 10
        (-54.577, 1.766, None),
        (-214.156, 3.562, 1.834),
        (9.23, 3.897, 1.497),
        (-19.179, d14, None),
        (78.621, 1.224, 1.83441),  # 15
        (-1935.117, d16, None),
        (-21.758, 1.0, 1.497),
        (-43.189, d18, None),
        (INF, 3.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9164259B2/example-4")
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
lens = build(table, epd=epd, angle=38.27)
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
