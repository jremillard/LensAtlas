"""Zoom lens, 17 elements, 17.51 to 164.8986 mm, f/3.60504 to 5.76821. Optiland 0.7.1.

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
    1: (4.85709, 1.9123, 38.8847, 1.5, 3.1, 27.8233, 15.954565),
    2: (10.8697, 20.3469, 12.0523, 9.8978, 17.8615, 13.0617, 15.954389),
    3: (28.5875, 39.797, 1.0, 1.5, 18.5902, 12.3331, 15.951925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.0153e-05, -3.19211e-08, -6.43627e-10, 3.55147e-12, 2.66776e-24, -2.26298e-28),
    13: (0.0, -9.57249e-06, 9.88186e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.06524e-05, 1.33013e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -8.77083e-06, 3.14909e-08, -6.84306e-10, 8.56895e-12, 0.0, 0.0),
    27: (0.0, 4.46319e-05, 6.77191e-09, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.34658e-05, 1.49028e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 1.01972e-05, -1.03884e-08, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 3.97637e-05, -7.00288e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (78.7058, 1.5, 1.84666),  # 1
        (51.0319, 8.2124, 1.497),
        (-310.9443, 0.15, None),
        (46.9651, 4.887, 1.618),
        (154.0893, d5, None),  # 5
        (-75.0518, 0.3, 1.5134),
        (-67.2924, 1.05, 1.883),
        (14.639, 4.0725, None),
        (-26.5481, 0.8, 1.72916),
        (55.0207, 0.15, None),  # 10
        (32.5123, 2.2928, 1.94595),
        (-234.3526, d12, None),
        (17.0765, 3.865, 1.68893),
        (-245.7102, 1.8359, None),
        (79.3766, 0.8, 1.85014),  # 15
        (11.4785, 4.2686, 1.497),
        (-132.0155, d17, None),
        (INF, 3.5, None),
        (31.2802, 3.095, 1.55332),
        (-23.004, 0.6, 1.80518),  # 20
        (-38.0342, d21, None),
        (22.6294, 0.6, 1.83481),
        (11.8542, 2.6604, None),
        (-15.3018, 0.6, 1.8042),
        (331.3289, 2.0992, 1.78472),  # 25
        (-40.717, 0.15, None),
        (42.2815, 3.0077, 1.5311),
        (-43.8823, d28, None),
        (21.4149, 4.8966, 1.5067),
        (200.3225, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8837055B2/embodiment-3")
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
lens = build(table, epd=epd, angle=35.026)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.2789)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.6825)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
