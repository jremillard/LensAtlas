"""Camera lens, 7 elements, 29.4 to 20.39 mm, f/3.56 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, object distance, d10, d12
    1: (8.25843, INF, 1.81, 16.41),
    2: (6.11511, 49.748, 6.87, 11.35),
    3: (4.03762, 20.073, 12.79, 5.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.01018e-05, -1.96853e-06, 2.65259e-08, -1.538e-10),
    2: (-1.512, 0.000111183, -2.30063e-06, 2.43499e-08, -9.7211e-11),
    9: (0.0, -4.27673e-05, -1.38786e-07, 3.67187e-09, -1.97732e-11),
    10: (0.0, 7.10611e-05, 7.09134e-08, -1.19545e-10, 1.25924e-11),
    11: (0.0, -3.8933e-05, 1.59672e-06, -2.82232e-08, 1.74647e-10),
    12: (0.0, -6.45827e-05, 1.3931e-06, -2.72708e-08, 1.69554e-10),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (120.643, 1.2, 1.58313),  # 1
        (13.015, 4.03, None),
        (20.388, 2.23, 1.68893),
        (-82.712, 2.45, None),
        (INF, 9.0, None),  # 5
        (-8.842, 0.8, 1.76182),
        (-64.178, 3.77, 1.717),
        (-12.546, 0.24, None),
        (23.315, 4.96, 1.497),
        (-13.786, d10, None),  # 10
        (-89.3, 1.0, 1.53071),
        (14.544, d12, None),
        (36.796, 3.6, 1.90043),
        (304.583, 16.33, None),
        (INF, 6.08, 1.51633),  # 15
        (INF, 0.75, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9791677B2/table-1")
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=20.78)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_2"] = focus(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
