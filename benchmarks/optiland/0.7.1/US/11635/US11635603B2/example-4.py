"""Zoom lens, 17 elements, 18.5 to 137.1 mm, f/3.37 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d12, d14, d21, d24, d29
    1: (5.48961, 1.5, 2.962, 26.115, 2.5, 11.306, 38.111608),
    2: (13.0467, 28.674, 4.304, 7.463, 7.495, 6.311, 70.711311),
    3: (23.356, 46.349, 7.318, 3.0, 8.806, 5.0, 77.951616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (21.2541, 2.73433e-06, -3.40694e-08, 8.73889e-11, -1.04437e-13),
    13: (-0.9881, 1.07136e-06, 1.3611e-08, 9.05198e-11, -2.63445e-13),
    22: (-0.4236, 2.56475e-06, -5.34939e-09, 1.12941e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d21, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (219.5586, 2.0, 1.84666),  # 1
        (76.5672, 8.1, 1.59319),
        (-193.1433, 0.1, None),
        (62.9929, 4.369, 1.816),
        (135.2434, d5, None),  # 5
        (200.0, 0.15, 1.55389),
        (264.2433, 1.2, 1.772499),
        (14.5524, 6.639, None),
        (-55.996, 1.0, 1.882997),
        (70.0778, 1.368, None),  # 10
        (34.2278, 4.994, 1.84666),
        (-40.2215, d12, None),
        (-38.0, 1.0, 1.816),
        (73.1158, d14, None),
        (INF, 0.4, None),  # 15
        (31.3375, 1.0, 2.00069),
        (17.5382, 4.02, 1.696797),
        (-45.2689, 0.1, None),
        (25.2062, 3.378, 1.530784),
        (-50.1174, 1.0, 1.90265),  # 20
        (221.7499, d21, None),
        (-49.6292, 1.0, 1.729157),
        (14.207, 2.838, 1.85026),
        (37.8185, d24, None),
        (-987.2356, 4.223, 1.49782),  # 25
        (-22.622, 0.1, None),
        (42.2054, 7.527, 1.48749),
        (-17.4688, 1.301, 1.882997),
        (-69.1566, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11635603B2/example-4")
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
lens = build(table, epd=epd, angle=39.0)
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
