"""Camera lens, 7 elements, 8.747 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 6.11611

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.53113605, -0.00042107345, -6.9731615e-06, 1.1549888e-07, 2.0080863e-09, -3.6623246e-11, 0.0, 0.0),
    4: (0.0, -0.00023102037, -6.416034e-06, 1.7943526e-07, -1.6392336e-09, 3.6189266e-12, -1.4070865e-13, 0.0),
    12: (-0.012427523, -0.00049831571, -6.7817037e-08, -1.1911453e-06, 5.0151701e-08, -8.0812494e-10, -4.3578279e-13, -2.2631205e-15),
    13: (-0.0065785585, -0.00060498027, -3.4634122e-05, -2.0940365e-07, -1.2417232e-08, -1.001868e-10, -6.1758119e-12, -7.2364914e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.21013, 1.0, 1.5168),  # 1
    (9.21712, 4.214, None),
    (1334.20589, 1.797, 1.8062),
    (-13.93507, 1.441, None),
    (INF, 4.044, None),  # 5
    (36.31558, 3.898, 1.497),
    (-7.51041, 0.75, 1.7888),
    (-9.83729, 0.1, None),
    (94.3137, 0.75, 1.7888),
    (8.49507, 3.547, 1.816),  # 10
    (-25.81637, 0.155, None),
    (9.18881, 2.497, 1.693),
    (5.46502, 2.707, None),
    (INF, 0.4, 1.5168),
    (INF, 3.191, None),  # 15
    (INF, 0.5, 1.5168),
    (INF, 0.55, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12449640B2/table-1")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=30.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
