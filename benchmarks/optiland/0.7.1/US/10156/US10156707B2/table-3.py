"""Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.81 to 6.83942. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d14, d16, d20
    1: (1.21522, 0.4, 10.19987, 4.7875, 2.59965, 0.600298),
    2: (1.72828, 1.58487, 5.13906, 9.2948, 2.84966, 0.600558),
    3: (2.91753, 7.5502, 2.83506, 11.17093, 3.95153, 0.600727),
    4: (5.1057, 12.12811, 0.5704, 14.0375, 3.49965, 0.600829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.31891e-05, 3.67047e-08, 0.0, 0.0),
    6: (0.0, -0.002626, 5.99532e-05, 8.21675e-06, -3.25393e-07),
    7: (0.0, -0.00278015, 0.000173673, -7.25525e-07, 0.0),
    11: (0.0, -0.00109066, 0.0, 0.0, 0.0),
    12: (0.0, 0.00218089, 0.0, 0.0, 0.0),
    14: (0.1731, 0.00193942, 0.000389327, 2.11441e-05, 0.0),
    15: (0.0, 0.000159177, 6.48193e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (15.3926, 0.4, 1.84666),  # 1
        (11.1253, 2.4, 1.62263),
        (-188.5599, d3, None),
        (-110.8316, 0.3, 1.83481),
        (4.9051, 1.9, None),  # 5
        (-33.6723, 0.7, 1.53113),
        (8.9314, 0.1, None),
        (7.8592, 1.0, 1.94595),
        (18.0, d9, None),
        (INF, 0.2, None),  # 10
        (3.9086, 2.0, 1.58913),
        (-8.4504, 0.2, None),
        (46.8242, 1.1, 1.63551),
        (4.4257, d14, None),
        (28.5749, 1.3, 1.53113),  # 15
        (-34.5274, d16, None),
        (INF, 0.21, 1.5168),
        (INF, 0.39, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10156707B2/table-3")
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
lens = build(table, epd=epd, angle=42.0932)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
