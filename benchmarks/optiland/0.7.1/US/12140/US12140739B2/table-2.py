"""Zoom lens, 18 elements, 24.8 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d26, d30, d32, d34
    1: (8.49315, 2.0, 23.054, 8.67, 2.76, 7.661, 3.109, 11.753954),
    2: (17.1233, 21.966, 7.122, 3.016, 2.196, 8.136, 10.012, 22.935327),
    3: (23.2534, 33.591, 2.0, 2.0, 2.542, 7.64, 12.574, 28.753434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.12101e-06, -1.77766e-09, 2.07046e-12, -3.82388e-16),
    20: (0.0, -1.59181e-05, -3.41748e-10, 5.2428e-11, -1.12143e-13),
    31: (0.0, -8.64573e-06, -1.8522e-08, 3.17657e-11, -2.40014e-13),
    33: (0.0, 1.15695e-06, 7.529e-10, -4.19329e-12, 4.10233e-15),
}  # fmt: skip


def rows(d5, d13, d19, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (11836.018, 2.5, 1.84666),  # 1
        (263.606, 3.519, 1.816),
        (996.8722, 0.2, None),
        (97.5302, 5.847, 1.816),
        (894.1609, d5, None),  # 5
        (469.8262, 2.0, 1.58887),
        (20.0932, 8.459, None),
        (-202.0263, 1.2, 1.7725),
        (46.2591, 0.2, None),
        (32.7348, 4.789, 1.7552),  # 10
        (757.6545, 3.868, None),
        (-30.1213, 1.2, 1.603),
        (-58.1128, d13, None),
        (INF, 1.5, None),
        (43.9945, 3.971, 1.90265),  # 15
        (1479.766, 0.603, None),
        (33.0299, 7.156, 1.49782),
        (-34.0457, 1.3, 1.816),
        (92.8728, d19, None),
        (124.224, 4.029, 1.77387),  # 20
        (-37.2228, 0.2, None),
        (-64.0093, 1.2, 1.85478),
        (21.9014, 6.529, 1.59319),
        (-90.1349, 0.921, None),
        (48.318, 5.294, 1.834),  # 25
        (-66.0132, d26, None),
        (-1051.5067, 3.25, 1.94595),
        (-55.5153, 0.431, None),
        (-85.9904, 1.2, 1.6968),
        (23.6335, d30, None),  # 30
        (-49.1357, 1.3, 1.9515),
        (-2454.5649, d32, None),
        (121.4403, 4.78, 1.88202),
        (-126.7893, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12140739B2/table-2")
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
lens = build(table, epd=epd, angle=42.57)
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
