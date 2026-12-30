"""Zoom lens, 17 elements, 18.5401 to 174.6008 mm, f/3.60548 to 5.7687. Optiland 0.7.1.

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
    1: (5.1422, 1.96, 38.7428, 1.8976, 3.1819, 28.2368, 16.133577),
    2: (11.5093, 20.6467, 11.2656, 10.6881, 18.5741, 12.8447, 16.132918),
    3: (30.2669, 40.1005, 1.0, 1.5, 16.4332, 14.9856, 16.12856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.10416e-05, -2.9286e-08, -6.98171e-10, 4.08074e-12, 1.7374e-24, -2.70044e-28),
    13: (0.0, -9.93011e-06, 5.89524e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.13075e-05, 1.02487e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -1.01537e-05, 1.79066e-08, -3.49077e-10, 4.2714e-12, 0.0, 0.0),
    27: (0.0, 4.25046e-05, 2.21671e-08, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.79639e-05, 1.43785e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 3.72666e-06, -3.41007e-09, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 2.7145e-05, -4.0567e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (80.3766, 1.5, 1.84666),  # 1
        (51.5659, 8.131, 1.497),
        (-256.3699, 0.15, None),
        (46.5087, 4.7622, 1.618),
        (146.3507, d5, None),  # 5
        (-64.7718, 0.1984, 1.5134),
        (-66.8729, 1.05, 1.883),
        (15.0289, 3.8129, None),
        (-27.5151, 0.8, 1.72916),
        (53.095, 0.15, None),  # 10
        (32.1292, 2.2332, 1.94595),
        (-264.573, d12, None),
        (17.0648, 4.1381, 1.68893),
        (-188.8195, 1.5971, None),
        (94.7672, 0.8, 1.85014),  # 15
        (11.65, 4.4558, 1.497),
        (-175.5436, d17, None),
        (INF, 3.5, None),
        (30.6165, 3.3145, 1.55332),
        (-22.2505, 0.6, 1.80518),  # 20
        (-35.7007, d21, None),
        (21.0017, 0.6, 1.83481),
        (11.4149, 2.3678, None),
        (-17.6, 0.6, 1.8042),
        (70.6621, 2.0669, 1.78472),  # 25
        (-59.2691, 0.15, None),
        (32.1103, 2.7451, 1.5311),
        (-66.8568, d28, None),
        (20.5977, 4.6937, 1.5067),
        (97.0676, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8837055B2/embodiment-4")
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
lens = build(table, epd=epd, angle=33.4645)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.7654)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.4972)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
