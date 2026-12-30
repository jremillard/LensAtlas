"""Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.7 to 6.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d20
    1: (4.45405, 23.9, 5.3, 4.41, 9.553177),
    2: (6.26118, 6.32, 9.97, 12.84, 9.523015),
    3: (7.12188, 2.0, 12.52, 19.09, 9.520693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.08194e-05, 2.92185e-07, -3.02179e-09, 9.34877e-12),
    6: (0.0, -3.64228e-05, -1.27201e-07, 2.00483e-09, -3.50116e-11),
    13: (0.0, -6.42989e-05, -9.139e-07, 2.69556e-08, -7.03374e-10),
    15: (0.0, 0.00022381, -8.52167e-06, 1.38799e-07, -7.68675e-10),
    16: (0.0, 0.000233871, -7.26776e-06, 1.11301e-07, -6.25541e-10),
}  # fmt: skip


def rows(d5, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (100.8418, 1.2, 1.83481),  # 1
        (12.6574, 0.2, 1.56093),
        (10.9951, 7.05, None),
        (21.4532, 2.4, 1.92286),
        (34.116, d5, None),  # 5
        (14.6028, 1.0, 1.851348),
        (9.813, 3.5, 1.755),
        (-124.9828, 1.5, None),
        (INF, 1.8, None),
        (31.613, 0.7, 1.953747),  # 10
        (11.23, 4.5, 1.496997),
        (-20.4731, 1.2, None),
        (34.6235, 0.9, 1.801387),
        (18.4344, d14, None),
        (-25.6503, 1.0, 1.801387),  # 15
        (390.0, d16, None),
        (-25.2964, 1.5, 1.953747),
        (-32.1124, 0.64, None),
        (-1068.6691, 4.2, 1.910822),
        (-34.4895, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-6")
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
lens = build(table, epd=epd, angle=42.715)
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
lens = build(table, epd=epd, angle=16.065)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
