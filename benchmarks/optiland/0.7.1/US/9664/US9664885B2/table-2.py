"""Zoom lens, 17 elements, 56.58 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d23, d29
    1: (12.5733, 1.53, 20.58, 2.0, 15.0),
    2: (21.9789, 23.89, 5.87, 4.38, 27.33),
    3: (30.2326, 33.88, 0.8, 2.1, 34.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -2.5357e-05, 4.03139e-07, 1.22767e-08, -1.35636e-10, 4.4245e-13),
    18: (0.0, 8.91706e-05, 8.5329e-07, 1.09231e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (48.119, 3.0, 1.48749),  # 1
        (201.498, 0.2, None),
        (71.951, 1.5, 1.8061),
        (31.86, 5.2, 1.48749),
        (-285.518, d5, None),  # 5
        (-92.574, 0.9, 1.72),
        (18.111, 2.7, 1.84666),
        (46.952, 1.8, None),
        (-45.312, 0.9, 1.7725),
        (210.852, d10, None),  # 10
        (21.2, 3.6, 1.66672),
        (-322.417, 1.9, None),
        (16.414, 5.0, 1.497),
        (-83.325, 0.9, 1.84666),
        (28.101, 2.9, None),  # 15
        (INF, 3.1, None),
        (107.117, 2.2, 1.58313),
        (5000.0, 3.5, None),
        (-62.876, 1.5, 1.8061),
        (-17.814, 0.6, 1.6935),  # 20
        (25.41, 3.02, None),
        (18.605, 2.8, 1.48749),
        (-29.243, d23, None),
        (783.879, 0.6, 1.6968),
        (11.627, 2.0, 1.54072),  # 25
        (33.61, 13.36, None),
        (-36.199, 3.3, 1.762),
        (-14.492, 1.0, 1.51633),
        (-221.311, d29, None),
        (INF, 1.5, 1.544),  # 30
        (INF, 1.78, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9664885B2/table-2")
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
lens = build(table, epd=epd, angle=13.57)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=5.77)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
