"""Zoom lens, 11 elements, 5.13 to 34.45 mm, f/3.51 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d21, d23
    1: (1.46154, 0.6, 8.66, 17.43, 1.0, 3.41),
    2: (2.34581, 4.99, 4.28, 9.72, 9.53, 2.59),
    3: (5.74167, 8.76, 0.5, 1.05, 18.19, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.20227e-05, -4.41726e-08, 2.02047e-08, -7.06606e-10),
    6: (0.0, 0.000121565, -1.36822e-07, 2.04976e-08, -6.73719e-10),
    7: (0.0, 0.000317622, -1.05265e-05, 2.20291e-07, -3.54143e-09),
    8: (0.0, -5.88966e-05, -7.49146e-06, -7.7001e-08, 0.0),
    12: (0.0, -0.000263292, 1.31949e-05, -1.72362e-06, 0.0),
    13: (0.0, 1.00751e-05, 1.54948e-05, -1.73639e-06, 0.0),
    15: (0.0, -0.000225513, 1.09723e-06, -7.0122e-08, 1.2122e-09),
    16: (0.0, 0.000231583, 1.27253e-06, -4.58123e-08, 1.24344e-09),
}  # fmt: skip


def rows(d6, d11, d14, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-48.541, 0.8, 2.00069),  # 1
        (16.832, 1.48, None),
        (INF, 10.0, 1.90366),
        (INF, 0.2, None),
        (18.089, 2.8, 1.72916),  # 5
        (-13.688, d6, None),
        (-15.666, 0.69, 1.83481),
        (10.42, 0.48, None),
        (22.849, 1.4, 1.92286),
        (-26.825, 0.7, 1.883),  # 10
        (28.091, d11, None),
        (7.984, 1.1, 1.62004),
        (12.841, 0.63, None),
        (INF, d14, None),
        (8.39, 4.2, 1.497),  # 15
        (-12.715, 0.15, None),
        (20.858, 3.13, 1.7331),
        (-11.096, 0.64, 2.0033),
        (45.444, 2.03, None),
        (29.628, 1.0, 1.883),  # 20
        (5.905, d21, None),
        (9.485, 2.6, 1.497),
        (-67.288, d23, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),  # 25
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7746562B2/table-5")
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
lens = build(table, epd=epd, angle=41.44)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.885)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.25)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
