"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.9 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.63893, 13.0728, 2.7689, 4.8633, 0.900613),
    2: (2.23095, 5.4928, 9.0559, 4.1212, 0.881563),
    3: (2.77695, 1.356, 19.5834, 2.4331, 0.896362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.817516, 0.000398608, -9.60784e-07, 7.46777e-07, -5.70138e-08, 1.99697e-09, -2.50606e-11),
    3: (0.0, 0.0001068, 3.36919e-08, -2.50692e-07, 2.0128e-08, -6.80328e-10, 9.19921e-12),
    6: (-0.204713, -0.000284482, -1.66013e-05, 3.34171e-06, -3.68981e-07, 0.0, 0.0),
    12: (0.0, -0.000260772, -2.07614e-05, -1.25482e-06, 0.0, 0.0, 0.0),
    13: (0.0, -4.09335e-05, -2.78087e-05, -1.25441e-06, 2.34071e-08, -1.36035e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (19.24312, 1.0, 2.0114),  # 1
        (5.30798, 2.35, None),
        (10.04205, 1.6, 2.14),
        (15.15011, d4, None),
        (INF, 0.35, None),  # 5
        (4.29075, 2.1, 1.80359),
        (11.14632, 0.4, 1.80518),
        (3.80613, 0.4769, None),
        (17.37936, 1.1441, 1.7725),
        (-6.27006, 0.4, 1.84666),  # 10
        (-14.15969, d11, None),
        (34.991, 1.52, 1.66547),
        (-20.70967, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-7")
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
lens = build(table, epd=epd, angle=38.1926)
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
