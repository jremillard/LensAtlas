"""Zoom lens, 9 elements, 1 to 2.94 mm, f/3.03 to 6.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d14, d16, d18
    1: (0.330033, 1.90212, 0.41369, 0.38614, 0.8612),
    2: (0.383459, 0.98604, 0.35509, 0.44474, 1.45446),
    3: (0.487562, 0.16214, 0.19202, 0.60782, 3.10802),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4124, 0.01484, 0.0293833, 0.0, 0.0),
    8: (-0.408, -0.0148182, 0.0, 0.122878, 0.0362602),
    9: (0.0, 0.0986346, 0.0, 0.0, 0.0),
    17: (0.0, -0.0185798, 0.00687964, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (2.2883, 0.092, 1.8061),  # 1
        (0.7373, 0.6564, None),
        (-9.1361, 0.0675, 1.72916),
        (3.9033, 0.0123, None),
        (1.7362, 0.2331, 1.80809),  # 5
        (6.0369, d6, None),
        (INF, 0.0307, None),
        (0.8589, 0.2822, 1.58913),
        (-7.278, 0.0491, None),
        (1.6834, 0.2331, 1.58267),  # 10
        (-1.8084, 0.0675, 1.801),
        (0.7855, 0.0859, None),
        (2.57, 0.2025, 1.48749),
        (-1.2299, d14, None),
        (-7.9755, 0.0736, 1.673),  # 15
        (5.2416, d16, None),
        (2.8221, 0.1411, 1.58913),
        (6.9412, d18, None),
        (INF, 0.0429, 1.5168),
        (INF, 0.092, None),  # 20
        (INF, 0.0429, 1.5168),
        (INF, 0.0307, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10551601B2/example-2")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
lens = build(table, epd=epd, angle=43.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
