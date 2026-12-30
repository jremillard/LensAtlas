"""Zoom lens, 10 elements, 6.5049 to 24.54 mm, f/3.6426 to 6.11547. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d18, d24
    1: (1.78578, 0.5, 8.0252, 6.1668, 1.6147, 2.652943),
    2: (3.08242, 4.6252, 3.9, 3.9649, 3.8166, 2.626741),
    3: (4.01277, 7.7435, 0.7816, 1.7902, 5.9914, 2.669149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000187045, 4.59316e-06, -2.3258e-07, 4.3531e-09, 0.0),
    6: (0.0, -2.08307e-05, 6.24682e-06, -2.86925e-07, 5.70515e-09, 0.0),
    12: (-2.46163, 0.000185901, -3.52144e-05, 8.4681e-06, -8.70148e-07, 3.09544e-08),
    17: (0.0, -0.00164196, 0.000207706, -1.64984e-05, 4.12615e-07, 0.0),
    18: (0.0, -0.000120394, 0.000271174, -1.52348e-05, 3.1984e-07, 0.0),
    21: (0.0, -0.00142694, 6.70968e-05, -4.61407e-06, 1.3599e-07, 0.0),
    22: (0.0, -0.001731, 9.74237e-05, -6.52469e-06, 1.86747e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (38.5878, 0.52, 1.92286),  # 1
        (12.2104, 1.7336, None),
        (INF, 8.5964, 1.84666),
        (INF, 0.3, None),
        (10.3013, 2.6264, 1.58332),  # 5
        (-18.8222, d6, None),
        (-50.7841, 0.4, 1.91082),
        (7.6681, 1.1309, None),
        (-10.6741, 0.4, 1.755),
        (12.6193, 0.9971, 1.94595),  # 10
        (-99.3063, d11, None),
        (9.7224, 1.2, 1.5441),
        (-67.3974, 0.7, None),
        (INF, d14, None),
        (5.7368, 3.0512, 1.497),  # 15
        (-19.431, 0.8331, None),
        (-54.3873, 0.6, 1.6074),
        (22.1781, d18, None),
        (455.2265, 0.4, 1.92286),
        (8.0012, 2.6881, None),  # 20
        (8.2401, 1.6138, 1.5441),
        (161.9223, 3.7514, None),
        (INF, 0.9, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8320051B2/embodiment-2")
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
lens = build(table, epd=epd, angle=33.755)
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
