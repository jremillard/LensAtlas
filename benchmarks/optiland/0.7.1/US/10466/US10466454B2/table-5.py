"""Zoom lens, 11 elements, 18.503 to 53.5 mm, f/3.62 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d21
    1: (4.62555, 1.0, 17.878, 4.739, 18.518576),
    2: (8.73818, 9.986, 6.525, 4.739, 30.304109),
    3: (13.3748, 25.233, 2.5, 4.739, 37.340467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.68932e-06, 3.45601e-09, 3.25066e-11, -1.38349e-13),
}  # fmt: skip


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (73.1346, 1.6, 1.84666),  # 1
        (47.7461, 4.468, 1.6968),
        (-2795.9453, d3, None),
        (86.1349, 1.3, 1.804),
        (11.7958, 6.0, None),  # 5
        (-86.9238, 1.0, 1.804),
        (38.6168, 0.1, None),
        (20.8772, 3.0, 1.84666),
        (111.9344, d9, None),
        (32.7034, 2.2, 1.6779),  # 10
        (-64.0118, d11, None),
        (INF, 0.5, None),
        (9.719, 3.1, 1.58913),
        (-45.7099, 1.1044, 1.95),
        (14.5899, 5.0, None),  # 15
        (30.0, 1.5, 1.90366),
        (200.0, 3.0, None),
        (296.9316, 2.1, 1.71999),
        (-22.1475, 1.6841, None),
        (-9.9417, 1.1, 1.804),  # 20
        (-24.7454, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10466454B2/table-5")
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
lens = build(table, epd=epd, angle=39.3)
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
