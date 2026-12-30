"""Zoom lens, 8 elements, 4.5752 to 21.9817 mm, f/3.24164 to 5.48053. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d3, d7, d13, d15, d17
    1: (1.41138, 0.5, 14.15, 2.048, 4.9461, 0.503931),
    2: (2.38384, 6.3389, 6.0612, 5.3574, 5.097, 0.481342),
    3: (4.01087, 13.3987, 1.45, 13.2555, 2.5471, 0.485598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.00635e-05, 2.00336e-08, -3.67849e-10, 2.0957e-12),
    4: (0.0, 0.000219524, -2.78331e-06, 1.69876e-08, -7.33419e-11),
    5: (-3.55559, 0.00264501, -6.55344e-05, 1.99956e-06, -3.03716e-08),
    9: (-0.336052, -0.000256554, -1.09572e-05, 1.81372e-06, 2.49143e-07),
    14: (0.0, 2.98603e-05, 1.32897e-05, -5.35963e-07, 9.83328e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (40.17948, 0.8, 1.84666),  # 1
        (23.56264, 2.9, 1.72916),
        (-78.62613, d3, None),
        (-32.30717, 0.9, 1.85976),
        (5.2224, 1.5766, None),  # 5
        (8.00312, 1.7, 1.94595),
        (16.49725, d7, None),
        (INF, 0.0, None),
        (4.75256, 2.5, 1.85976),
        (-35.91834, 0.4, 1.84666),  # 10
        (4.16751, 0.6, None),
        (27.28345, 1.7, 1.72916),
        (-10.0604, d13, None),
        (69.06646, 1.8, 1.58913),
        (-16.68187, d15, None),  # 15
        (INF, 1.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8488252B2/example-i-2")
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
lens = build(table, epd=epd, angle=42.9876)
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
