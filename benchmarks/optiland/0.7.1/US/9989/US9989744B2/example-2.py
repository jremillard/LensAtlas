"""Zoom lens, 16 elements, 10.3 to 97 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d16, d22, d27
    1: (2.94286, 2.0, 18.865, 5.283, 2.502, 7.241, 14.350639),
    2: (9.61538, 30.607, 3.375, 4.127, 3.658, 3.302, 33.716305),
    3: (17.3214, 41.889, 2.0, 1.4, 6.385, 3.3, 35.289715),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.03e-06, 2.6e-08, -4.85e-10),
    20: (0.0, 2.72e-05, -6.63e-08, 0.0),
    23: (0.0, -9.13e-06, 3.14e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (161.271, 1.6, 1.95),  # 1
        (49.424, 6.736, 1.49782),
        (-163.134, 0.1, None),
        (42.661, 5.13, 1.804),
        (174.429, d5, None),  # 5
        (81.138, 1.2, 1.816),
        (8.43, 3.674, None),
        (-20.479, 1.0, 1.883),
        (120.0, 0.1, None),
        (20.642, 3.336, 1.80809),  # 10
        (-21.855, 1.0, 1.83481),
        (-2443.66, d12, None),
        (INF, d13, None),
        (32.818, 1.0, 1.954),
        (12.652, 3.417, 1.75484),  # 15
        (-38.178, d16, None),
        (14.363, 4.402, 1.49782),
        (-19.407, 1.0, 1.88087),
        (-31.773, 2.035, None),
        (-36.627, 1.0, 1.883),  # 20
        (7.873, 2.75, 1.95),
        (20.46, d22, None),
        (34.272, 3.115, 1.618),
        (-25.939, 0.1, None),
        (29.742, 4.552, 1.58144),  # 25
        (-10.558, 1.2, 1.954),
        (-228.6, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9989744B2/example-2")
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
lens = build(table, epd=epd, angle=39.9)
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
