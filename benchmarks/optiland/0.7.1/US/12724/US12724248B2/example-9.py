"""Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.91 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.7766, 2.0, 19.8455, 34.6173, 24.1171, 8.4098, 12.7819, 4.8535, 1.001261),
    2: (40.8339, 36.4744, 13.2866, 15.4078, 15.413, 6.7494, 11.8574, 7.4388, 1.000396),
    3: (66.4349, 68.1324, 7.3989, 1.0, 4.0495, 3.0, 19.9307, 3.1082, 1.00726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -2.25179e-06, -1.59938e-09, -1.75765e-12, -1.07944e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.31244e-06, 2.54535e-08, -4.67936e-10, 5.59227e-12, -4.27844e-14, 2.06535e-16, -6.05297e-19, 9.78144e-22, -6.64836e-25),
    25: (4.89993, -6.50791e-06, 7.90541e-09, -6.74929e-11, 2.228e-13, -3.40005e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.23687, 9.81903e-07, 4.60125e-09, -4.80557e-11, 1.725e-13, -2.72466e-16, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (187.98, 2.0, 1.7859),  # 1
        (94.6616, 8.1932, 1.437),
        (-919.8502, 0.15, None),
        (83.2321, 8.4267, 1.437),
        (-6249.7235, d5, None),  # 5
        (194.9554, 1.5, 1.437),
        (39.881, d7, None),
        (-89.0379, 1.1, 1.55032),
        (57.2432, 2.3365, 1.85883),
        (106.5123, d10, None),  # 10
        (47.8952, 2.4851, 1.8707),
        (76.7883, d12, None),
        (INF, 1.2, None),
        (61.8479, 3.1839, 1.8061),
        (137.8128, 0.15, None),  # 15
        (62.3801, 1.05, 1.8061),
        (30.1993, 7.2818, 1.437),
        (-386.7306, 2.418, None),
        (-89.5339, 2.2295, 1.80809),
        (-52.4623, 1.69, 1.6935),  # 20
        (76.1446, 1.0, None),
        (48.4878, 8.0389, 1.437),
        (-43.5994, 1.05, 1.85451),
        (-571.7137, 0.9023, None),
        (66.6207, 7.6445, 1.7645),  # 25
        (-44.9262, d26, None),
        (-341.2854, 1.86, 1.86966),
        (-100.167, 1.4619, None),
        (-215.1811, 0.8, 1.755),
        (31.8982, d30, None),  # 30
        (59.9265, 5.4081, 1.651),
        (-108.3618, d32, None),
        (105.5837, 1.0, 1.437),
        (47.9091, 6.3338, None),
        (-44.798, 1.0, 1.497),  # 35
        (-15833.3658, 29.9808, None),
        (INF, 2.5, 1.5168),
        (INF, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12724248B2/example-9")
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
lens = build(table, epd=epd, angle=16.42)
out["ih"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
