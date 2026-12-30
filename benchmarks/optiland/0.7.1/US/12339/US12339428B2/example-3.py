"""Zoom lens, 18 elements, 24.72 to 194.043 mm, f/4.12 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d17, d25, d28, d32
    1: (6.00007, 1.56355, 18.90672, 10.22026, 6.4992, 10.45535, 9.29026),
    2: (10.0, 16.96393, 9.7796, 5.92276, 5.70254, 15.5495, 19.244964),
    3: (17.9188, 42.92481, 3.82294, 2.94135, 5.42574, 18.80771, 28.464161),
    4: (29.8526, 58.95782, 0.5, 1.2, 2.5, 23.4748, 34.527042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.9193, 5.26888e-06, -1.61582e-08, 5.3791e-11, -9.15512e-14),
    14: (5.0, 8.64764e-07, -1.04249e-08, -8.45595e-12, 4.36832e-13),
    16: (-1.0411, -5.82687e-06, 1.89727e-08, -3.04157e-10, 1.94188e-12),
    25: (0.0633, 1.55522e-05, -4.60661e-08, 2.01166e-10, -8.69226e-13),
    28: (-1.0, -8.62706e-06, 9.53672e-08, -5.21848e-10, 1.74761e-12),
}  # fmt: skip


def rows(d5, d14, d17, d25, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (151.3952, 2.0, 1.84666),  # 1
        (87.2806, 5.928, 1.59319),
        (-1349.859, 0.1, None),
        (76.7487, 4.4238, 1.59319),
        (320.357, d5, None),  # 5
        (395.1403, 1.25, 1.883),
        (17.9444, 4.0881, None),
        (172.0131, 1.0, 1.944421),
        (41.2622, 0.6317, None),
        (28.091, 3.7608, 1.92286),  # 10
        (282.0417, 1.6588, None),
        (-43.9082, 1.6452, 1.78472),
        (-19.4929, 1.1, 1.839318),
        (-367.313, d14, None),
        (INF, 1.823, None),  # 15
        (25.2025, 2.7754, 1.609605),
        (116.8971, d17, None),
        (27.7315, 3.2255, 1.59319),
        (-829.3049, 0.7234, None),
        (31.9256, 2.0849, 1.953747),  # 20
        (14.4283, 4.6386, 1.48749),
        (87.2035, 0.773, None),
        (61.3969, 5.242, 1.49782),
        (-18.0219, 4.1197, 1.882023),
        (-25.6911, d25, None),  # 25
        (-1678.9249, 3.0141, 1.902),
        (-33.6869, 1.0, 1.85108),
        (40.9152, d28, None),
        (-15.445, 1.25, 1.816),
        (-29.1017, 0.1, None),  # 30
        (-162.7939, 2.9649, 1.95),
        (-61.0034, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12339428B2/example-3")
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
lens = build(table, epd=epd, angle=41.9483)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
