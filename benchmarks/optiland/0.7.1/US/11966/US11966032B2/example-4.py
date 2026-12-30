"""Zoom lens, 10 elements, 16.48 to 48.56 mm, f/3.49 to 6.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d18
    1: (4.72206, 23.92, 7.15, 3.26, 9.552826),
    2: (6.7471, 5.99, 11.38, 11.18, 9.887567),
    3: (7.22619, 2.0, 13.4, 18.49, 8.70676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.01896e-05, 8.69299e-08, -1.6231e-10, -1.75455e-13),
    6: (0.0, -2.32045e-05, -3.43812e-07, 7.1177e-09, -8.59494e-11),
    13: (0.0, -4.01902e-05, 4.96254e-07, -5.88669e-08, 1.11602e-09),
    15: (0.0, 5.77251e-05, -2.91771e-06, 5.88232e-08, -3.04864e-10),
    16: (0.0, 0.000105257, -2.44529e-06, 4.19957e-08, -2.44101e-10),
}  # fmt: skip


def rows(d5, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (169.182, 1.2, 1.83481),  # 1
        (13.8308, 0.1, 1.56093),
        (12.7005, 4.7, None),
        (18.7978, 2.47, 1.92286),
        (28.2383, d5, None),  # 5
        (15.6168, 1.1, 1.83441),
        (10.3108, 3.0, 1.755),
        (202.8228, 1.5, None),
        (INF, 2.3, None),
        (57.1584, 1.1, 1.953747),  # 10
        (15.9047, 3.5, 1.496997),
        (-19.4256, 1.4, None),
        (9.6189, 1.1, 1.801387),
        (9.2769, d14, None),
        (-22.2675, 1.1, 1.801387),  # 15
        (150.0, d16, None),
        (-114.9236, 4.0, 1.953747),
        (-30.5298, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-4")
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
lens = build(table, epd=epd, angle=43.805)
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
