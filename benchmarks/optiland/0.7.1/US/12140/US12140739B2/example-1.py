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
    1: (8.49315, 2.0, 18.977, 9.078, 2.614, 7.108, 3.198, 13.080984),
    2: (17.1233, 20.511, 5.779, 3.248, 2.197, 7.282, 9.812, 25.531918),
    3: (23.2534, 30.687, 2.0, 2.0, 2.001, 6.363, 13.117, 33.88656),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.79734e-06, -1.48626e-09, 2.33651e-12, -3.91747e-17),
    20: (0.0, -1.24053e-05, 2.41375e-10, 1.23614e-11, -2.66251e-14),
    26: (0.0, 1.94712e-06, -7.52657e-09, -2.53945e-12, 9.10643e-15),
    31: (0.0, -5.72467e-06, -2.8579e-08, 9.21679e-11, -4.86764e-13),
}  # fmt: skip


def rows(d5, d13, d19, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (11820.305, 2.5, 1.84666),  # 1
        (254.8436, 3.832, 1.59319),
        (1938.986, 0.2, None),
        (81.3609, 6.634, 1.816),
        (717.8392, d5, None),  # 5
        (170.2224, 2.0, 1.67798),
        (19.0228, 8.03, None),
        (-102.7918, 1.2, 1.59319),
        (39.9274, 0.2, None),
        (30.7705, 3.844, 1.85),  # 10
        (120.745, 4.556, None),
        (-26.699, 1.2, 1.603),
        (-48.194, d13, None),
        (INF, 1.5, None),
        (51.8883, 3.971, 1.90265),  # 15
        (-335.1012, 0.2, None),
        (34.2757, 7.394, 1.49782),
        (-32.4829, 1.3, 1.816),
        (124.5969, d19, None),
        (73.3752, 4.605, 1.82098),  # 20
        (-40.9497, 0.222, None),
        (-60.6253, 1.2, 1.85478),
        (23.235, 6.747, 1.49782),
        (-68.9735, 0.93, None),
        (51.1526, 5.532, 1.80604),  # 25
        (-59.8674, d26, None),
        (364.3227, 3.545, 1.94595),
        (-58.9057, 0.2, None),
        (-87.4737, 1.2, 1.7725),
        (26.6831, d30, None),  # 30
        (-54.3769, 1.3, 1.9515),
        (226.2913, d32, None),
        (84.9939, 5.357, 1.83481),
        (-133.1562, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12140739B2/example-1")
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
