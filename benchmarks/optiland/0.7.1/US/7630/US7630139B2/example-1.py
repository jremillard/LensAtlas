"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25, d27
    1: (13.3206, 0.6088, 9.1727, 0.7152, 10.7428, 0.5023),
    2: (5.0881, 12.3146, 5.6993, 3.5247, 7.9332, 0.499689),
    3: (1.1747, 20.9274, 1.0, 9.4833, 1.9747, 0.486827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00012818, -1.0863e-06, 8.176e-09, -1.8561e-10),
    23: (0.0, 0.00097803, -1.0548e-06, 5.4289e-07, -8.9569e-08),
    24: (0.0, -6.8701e-09, 3.579e-08, -1.8047e-07, 6.0633e-09),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (96.245, 0.7, 1.85135),  # 1
        (9.751, 3.34, None),
        (INF, 13.55, 1.90366),
        (INF, 0.1, None),
        (13.448, 2.0, 1.84666),  # 5
        (54.819, 0.6, 1.90366),
        (13.002, d7, None),
        (26.102, 0.6, 1.84666),
        (11.458, 2.85, 1.72916),
        (-47.679, 0.1, None),  # 10
        (20.173, 1.62, 1.72916),
        (-1306.596, d12, None),
        (-16.096, 0.92, 1.94595),
        (-6.817, 0.6, 1.883),
        (14.752, d15, None),  # 15
        (INF, 0.5, None),
        (5.887, 1.35, 1.8042),
        (10.616, 0.19, None),
        (7.161, 0.75, 1.8061),
        (3.454, 3.75, 1.497),  # 20
        (-20.703, 1.57, None),
        (-6.025, 0.7, 1.607),
        (-268.109, d23, None),
        (14.987, 2.15, 1.53048),
        (-18.498, d25, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630139B2/example-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
