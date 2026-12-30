"""Zoom lens, 18 elements, 24.8 to 67.9 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d7, d13, d26, d30, d32, d34
    1: (7.08571, 2.0, 17.679, 20.371, 4.463, 8.754, 3.289, 11.75513),
    2: (14.2857, 19.897, 14.397, 5.813, 2.867, 8.749, 13.586, 20.531108),
    3: (19.4, 29.314, 13.852, 2.0, 2.0, 8.885, 24.053, 22.231576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.50942e-06, -6.77248e-09, 6.81523e-12, -1.86349e-15),
    20: (0.0, -2.45608e-05, -6.09341e-09, 4.2389e-11, -3.30984e-13),
    26: (0.0, -1.46127e-06, -1.78339e-08, 1.84178e-11, -1.65357e-13),
    31: (0.0, -1.14793e-07, -2.17369e-08, 6.66752e-11, -6.03155e-13),
}  # fmt: skip


def rows(d5, d7, d13, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (800.0, 2.5, 1.84666),  # 1
        (161.6173, 3.0, 1.59319),
        (233.4567, 0.2, None),
        (88.3647, 5.578, 1.816),
        (1494.7667, d5, None),  # 5
        (500.0, 2.0, 1.67798),
        (20.0442, d7, None),
        (-23.6909, 1.2, 1.59319),
        (-99.5585, 0.2, None),
        (130.0428, 3.826, 1.85),  # 10
        (-52.3275, 1.221, None),
        (-32.7025, 1.2, 1.603),
        (-46.7034, d13, None),
        (INF, 1.658, None),
        (42.4477, 4.725, 1.7552),  # 15
        (-240.9219, 1.366, None),
        (27.1858, 6.996, 1.49782),
        (-51.9273, 1.3, 2.00069),
        (50.0514, 2.382, None),
        (108.1669, 2.719, 1.66755),  # 20
        (-76.2004, 0.2, None),
        (-3410.9598, 1.2, 1.85478),
        (20.2029, 7.635, 1.49782),
        (-49.1628, 1.439, None),
        (149.7679, 6.074, 1.72825),  # 25
        (-30.1914, d26, None),
        (-162.6654, 2.46, 1.94594),
        (-61.8074, 0.2, None),
        (86.8437, 2.035, 1.804),
        (28.2564, d30, None),  # 30
        (-20.2693, 1.3, 1.9515),
        (-44.8147, d32, None),
        (15425.48, 2.506, 1.84666),
        (-190.6511, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12140739B2/example-4")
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
lens = build(table, epd=epd, angle=42.54)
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
