"""Zoom lens, 12 elements, 6.048 to 29.95806 mm, f/3.6236 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d8, d13, d14, d19, d21
    1: (1.66906, 0.69996, 8.68986, 6.41501, 4.02302, 4.97272),
    2: (3.33053, 5.50353, 3.88513, 5.12517, 4.25448, 6.00781),
    3: (5.07764, 7.99299, 1.39688, 1.19915, 12.71186, 1.49982),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3222, 8.2067e-06, 7.9299e-08, -6.6598e-10),
    11: (-0.1881, 0.00010254, -8.9315e-05, 4.8255e-06),
    12: (-0.3428, -0.00017797, 3.3674e-06, 0.0),
    13: (-0.1944, 3.5521e-05, -8.4873e-05, 5.2852e-06),
    15: (-0.5903, 6.5968e-05, -7.8382e-06, 1.8797e-06),
    16: (-0.7555, 0.0006728, -1.7143e-05, 2.7781e-06),
    20: (-0.7057, -4.2663e-06, 5.2093e-06, -1.6788e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (55.7076, 1.0, 2.14352),  # 1
        (13.068, 1.7, None),
        (INF, 9.8, 2.14352),
        (INF, 0.2, None),
        (35.2628, 2.2, 1.7432),  # 5
        (-25.7069, 0.15, None),
        (18.3036, 1.8, 1.8061),
        (-148.8809, d8, None),
        (-28.2459, 0.5, 1.816),
        (11.7462, 0.9, None),  # 10
        (-15.5515, 0.5, 1.73),
        (-6.7295, 0.6, 1.6935),
        (108.387, d13, None),
        (INF, d14, None),
        (6.2601, 2.5, 1.83481),  # 15
        (-19.9479, 0.15, None),
        (11.7692, 1.6, 1.6968),
        (-22.5257, 0.5, 2.00069),
        (4.5015, d19, None),
        (9.2714, 1.6, 1.5254),  # 20
        (29.6154, d21, None),
        (72.3506, 0.6, 2.14352),
        (11.1612, 2.0, 1.51633),
        (-17.0899, 0.6, None),
        (INF, 0.8, 1.51633),  # 25
        (INF, 0.4994, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8446678B2/example-2")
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
lens = build(table, epd=epd, angle=36.8)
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
