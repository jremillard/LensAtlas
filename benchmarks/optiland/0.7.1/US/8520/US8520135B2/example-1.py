"""Zoom lens, 9 elements, 7.00943 to 35.00249 mm, f/2.84 to 3.8784. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d9, d14, d16
    1: (2.46811, 0.65, 17.19034, 0.8, 7.65597, 2.12115),
    2: (5.30303, 8.83784, 6.04002, 0.79787, 6.424, 5.35351),
    3: (9.02498, 14.65673, 1.50167, 0.79787, 15.77566, 4.13256),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-0.1059, 3.46e-07, 4.6678e-09),
    6: (-0.6957, -0.00012458, 3.0542e-06),
    7: (-0.7528, -0.00043041, 2.1935e-05),
    8: (-0.969, -0.00013472, 7.2254e-06),
    10: (3.7659, -0.00038282, 1.5704e-05),
    11: (-0.9658, -0.00022045, 1.4126e-05),
    15: (-0.9236, 3.1124e-05, 2.9451e-07),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (26.445, 0.8, 1.84666),  # 1
        (13.8156, 2.7, 1.73077),
        (-192.7244, d3, None),
        (43.7694, 0.7, 1.6968),
        (10.8906, 2.2, None),  # 5
        (-15.3637, 1.0, 1.63494),
        (-6.7944, 0.9, 1.7432),
        (-208.001, d8, None),
        (INF, d9, None),
        (24.1688, 1.8, 1.7425),  # 10
        (-19.2188, 0.15, None),
        (5.4497, 2.7, 1.6968),
        (13.4248, 0.6, 1.84666),
        (4.2048, d14, None),
        (10.9456, 2.0, 1.58313),  # 15
        (-35.4704, d16, None),
        (INF, 0.758, 1.54771),
        (INF, 0.4787, None),
        (INF, 0.3989, 1.51633),
        (INF, 1.3603, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8520135B2/example-1")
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
lens = build(table, epd=epd, angle=30.3)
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
