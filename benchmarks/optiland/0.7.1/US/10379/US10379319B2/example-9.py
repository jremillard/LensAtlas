"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18

POSITIONS = {  # entrance pupil diameter, d8, d17, d21, d27, d29
    1: (4.12, 26.754, 2.0, 11.786, 5.019, 19.611088),
    2: (6.305, 7.684, 7.9, 5.887, 17.035, 20.201195),
    3: (8.4875, 0.5, 9.425, 4.361, 34.14, 18.089172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 9.52593e-06, -6.95106e-09, 1.8177e-12, 4.34677e-16),
    2: (-0.896, -2.28424e-05, 3.8522e-08, -4.02855e-11, 2.50646e-14),
    4: (0.0, 3.45313e-05, 2.43926e-08, -5.26585e-11, -1.44105e-14),
    9: (0.0, -3.39462e-06, -4.52751e-09, 0.0, 0.0),
    14: (0.0, -3.9954e-06, 6.90128e-09, -7.15162e-11, 2.30252e-13),
    24: (0.0, 2.95224e-06, 6.31531e-09, -6.95778e-11, 9.58472e-14),
    28: (0.0, 3.07452e-06, 6.73524e-10, 1.35472e-11, -3.33968e-14),
    29: (0.0, 7.09095e-06, -3.53806e-09, 1.19967e-11, -2.8878e-14),
}  # fmt: skip


def rows(d8, d17, d21, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (748.12416, 2.0, 1.8208),  # 1
        (24.27981, 6.249, None),
        (82.72688, 2.0, 1.90043),
        (29.19843, 11.941, None),
        (-38.35396, 2.0, 1.49782),  # 5
        (123.88139, 0.15, None),
        (58.33566, 5.662, 2.001),
        (-157.62198, d8, None),
        (53.58324, 6.922, 1.58313),
        (-22.47903, 1.5, 1.65454),  # 10
        (-43.3684, 0.15, None),
        (-111.21206, 1.5, 1.51742),
        (108.5298, 7.626, None),
        (45.76109, 1.5, 1.82227),
        (27.94575, 10.712, 1.48749),  # 15
        (-23.08227, 1.5, 1.68893),
        (-31.09319, d17, None),
        (INF, 4.0, None),
        (-95.69123, 1.5, 1.744),
        (28.24642, 3.135, 1.80244),  # 20
        (114.16154, d21, None),
        (45.66871, 6.767, 1.49782),
        (-24.10121, 1.5, 1.88202),
        (-36.88706, 0.15, None),
        (51.43628, 1.5, 1.90043),  # 25
        (17.97428, 6.908, 1.49782),
        (53.78862, d27, None),
        (-135.0, 4.998, 1.7725),
        (-46.245, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10379319B2/example-9")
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
lens = build(table, epd=epd, angle=54.0)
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
