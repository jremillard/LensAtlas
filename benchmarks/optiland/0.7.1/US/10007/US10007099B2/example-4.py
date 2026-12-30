"""Zoom lens, 14 elements, 14.26 to 99.06 mm, f/3.6 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d20, d25, d27
    1: (3.96111, 2.178, 26.288, 2.387, 3.661, 13.5, 1.069015),
    2: (7.516, 13.391, 9.032, 4.195, 8.061, 17.688, 1.148575),
    3: (18.0109, 29.559, 2.379, 14.395, 2.0, 13.688, 0.96633),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 2.0212e-05, 4.4038e-07, 1.2928e-08),
    14: (0.0, 9.602e-05, 7.0304e-07, 1.656e-08),
    18: (0.0, -8.8546e-05, 2.7168e-08, 0.0),
    20: (0.0, -5.0144e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (55.068, 1.2, 1.8467),  # 1
        (35.333, 5.32, 1.497),
        (482.141, 0.1, None),
        (39.209, 4.129, 1.6968),
        (183.047, d5, None),  # 5
        (-6788.303, 0.8, 1.883),
        (10.292, 4.753, None),
        (-34.335, 0.8, 1.883),
        (32.325, 0.1, None),
        (21.895, 2.847, 1.9229),  # 10
        (-104.275, d11, None),
        (INF, 0.1, None),
        (15.819, 4.124, 1.7308),
        (-50.999, 2.696, None),
        (-38.375, 0.8, 1.9037),  # 15
        (13.826, 6.345, 1.497),
        (-12.402, d17, None),
        (224178.55, 4.2, 1.5831),
        (-33.203, 2.0, 1.882),
        (-34.848, d20, None),  # 20
        (-45.157, 0.8, 1.883),
        (24.457, 0.963, 1.497),
        (23.855, 1.604, None),
        (28.021, 3.034, 1.6541),
        (-101.53, d25, None),  # 25
        (INF, 4.2, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/example-4")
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
lens = build(table, epd=epd, angle=37.184)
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
