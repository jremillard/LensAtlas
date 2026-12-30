"""Zoom lens, 12 elements, 5.4611 to 25.5564 mm, f/2.50283 to 4.63821. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d2, d8, d19, d21, d23
    1: (2.18197, 0.2508, 22.0066, 2.6822, 2.7794, 5.692636),
    2: (3.53427, 3.6323, 9.2968, 6.9034, 2.7592, 6.041702),
    3: (5.50997, 6.4315, 0.5008, 17.7393, 2.4089, 5.860562),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.81915, -0.000121714, 1.78239e-06, 4.64027e-08, -8.88492e-10),
    6: (0.0, -0.000100118, 2.42593e-07, 1.17142e-07, -1.80097e-09),
    11: (0.0, -0.000135671, 1.43215e-06, -9.27794e-07, 4.72578e-08),
    16: (0.0, 0.000627422, -1.83309e-05, 0.0, 0.0),
    17: (0.0, 0.000745076, -1.48304e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (21.769, 2.691, 1.70196),  # 1
        (760.725, d2, None),
        (398.941, 0.4, 1.68301),
        (7.959, 3.359, None),
        (-143.976, 0.5, 1.69384),  # 5
        (13.388, 1.555, None),
        (12.303, 1.041, 1.99),
        (19.966, d8, None),
        (8.796, 1.633, 1.90935),
        (154.408, 0.15, None),  # 10
        (8.934, 1.635, 1.772),
        (-18.797, 0.008, 1.56732),
        (-18.797, 0.3, 1.91586),
        (5.664, 1.43, None),
        (INF, 1.731, None),  # 15
        (-6.873, 0.4, 1.54515),
        (-12.321, 0.1, None),
        (38.393, 1.513, 1.52453),
        (-8.569, d19, None),
        (-97.968, 0.5, 1.52501),  # 20
        (20.262, d21, None),
        (11.299, 1.587, 1.90813),
        (70.368, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379317B2/embodiment-6")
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
lens = build(table, epd=epd, angle=36.9762)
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
