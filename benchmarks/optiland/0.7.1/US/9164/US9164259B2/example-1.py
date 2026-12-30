"""Zoom lens, 10 elements, 18 to 56 mm, f/3.55 to 4.55. Optiland 0.7.1.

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
    1: (5.07042, 0.5, 16.843, 3.261, 4.583, 12.0, 1.002852),
    2: (7.9375, 8.676, 6.938, 4.366, 3.478, 20.215, 1.004594),
    3: (12.3077, 25.427, 1.71, 5.824, 2.02, 27.024, 1.005354),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.91115e-05, -4.46317e-07, 9.77551e-09),
    11: (0.0, 7.87781e-05, -3.42308e-07, 8.79927e-09),
    15: (0.0, -0.00020668, -1.67531e-06, -2.34208e-08),
    16: (0.0, -8.32799e-05, -7.41376e-07, -1.02402e-08),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (43.92, 2.2, 1.84666),  # 1
        (31.86, 5.859, 1.72916),
        (128.093, d3, None),
        (70.71, 1.2, 1.834),
        (12.305, 9.331, None),  # 5
        (-57.304, 0.8, 1.56732),
        (15.475, 3.288, 1.84666),
        (113.257, d8, None),
        (INF, 1.0, None),
        (11.255, 4.134, 1.58313),  # 10
        (-41.229, 0.998, None),
        (-76.032, 1.0, 1.70154),
        (7.695, 7.744, 1.497),
        (-17.959, d14, None),
        (-15.747, 3.259, 1.4971),  # 15
        (-11.32, d16, None),
        (-17.404, 1.0, 1.72916),
        (-181.898, d18, None),
        (INF, 3.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9164259B2/example-1")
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
