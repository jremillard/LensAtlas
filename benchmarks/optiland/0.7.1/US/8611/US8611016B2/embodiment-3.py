"""Zoom lens, 17 elements, 17.51 to 164.9003 mm, f/3.60518 to 5.76897. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d21, d28, d30
    1: (4.8569, 1.895, 38.9163, 1.5, 3.1, 27.829, 15.972133),
    2: (10.87, 21.0124, 12.8343, 8.4646, 16.7748, 14.1542, 15.972178),
    3: (28.584, 39.8115, 1.0, 1.5, 18.8282, 12.1008, 15.968946),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 1.93253e-05, -3.16908e-08, -6.40929e-10, 3.54689e-12, 2.66112e-24, -2.02843e-28),
    13: (0.0, -9.80366e-06, 1.05306e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.02788e-05, 1.48632e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -8.80224e-06, 3.58312e-08, -8.16452e-10, 1.02445e-11, 0.0, 0.0),
    27: (0.0, 4.18434e-05, 1.14558e-08, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.29529e-05, 1.47395e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 9.80214e-06, -1.0095e-08, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 3.88774e-05, -6.79912e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (78.8774, 1.5, 1.84666),  # 1
        (51.1199, 8.2057, 1.497),
        (-309.8405, 0.15, None),
        (46.9303, 4.8727, 1.618),
        (153.2666, d5, None),  # 5
        (-78.1668, 0.3, 1.5134),
        (-69.056, 1.05, 1.883),
        (14.6086, 4.087, None),
        (-26.2586, 0.8, 1.72916),
        (54.9667, 0.15, None),  # 10
        (32.5754, 2.2909, 1.94595),
        (-229.6823, d12, None),
        (17.1027, 3.8662, 1.68893),
        (-252.1369, 1.8355, None),
        (78.9486, 0.8, 1.85014),  # 15
        (11.5076, 4.2801, 1.497),
        (-128.6616, d17, None),
        (INF, 3.5, None),
        (31.4057, 3.0985, 1.55332),
        (-22.9945, 0.6, 1.80518),  # 20
        (-38.0884, d21, None),
        (23.5604, 0.6, 1.83481),
        (12.0238, 2.6467, None),
        (-15.5011, 0.6, 1.8042),
        (309.5236, 2.1093, 1.78472),  # 25
        (-40.5984, 0.15, None),
        (40.4163, 3.0154, 1.5311),
        (-46.2137, d28, None),
        (21.4448, 4.8483, 1.5067),
        (186.7431, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8611016B2/embodiment-3")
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
lens = build(table, epd=epd, angle=35.0198)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.2522)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.684)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
