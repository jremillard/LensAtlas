"""Projection zoom lens, 17 elements, -12.5 to -13.9 mm, f/2 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27  # not given in the patent
EPD = 0.63  # no value depends on it

POSITIONS = {  # d7, d15, d23, d34, d40
    1: (2.24, 1.63, 5.84, 0.5, 6.032581),
    2: (4.27, 0.5, 0.5, 4.93, 6.033686),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.685, -2.336e-05, -1.96e-07, 3.509e-09, -2.113e-11, 4.005e-14),
    2: (-0.7281, -0.000189, -4.63e-10, -1.11e-09, 7.618e-11, -9.632e-13),
}  # fmt: skip


def rows(d7, d15, d23, d34, d40):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (11.731, 2.38, 1.677),  # 1
        (6.147, 5.37, None),
        (16.57, 5.21, 1.799),
        (130.697, 1.42, None),
        (-39.422, 6.0, 1.612),  # 5
        (11.401, 5.65, 1.772),
        (-28.798, d7, None),
        (INF, 1.47, None),
        (INF, 4.47, None),
        (-9.175, 1.86, 1.698),  # 10
        (-236.127, 1.49, None),
        (-28.694, 4.52, 1.772),
        (-11.784, 0.5, None),
        (-150.946, 4.33, 1.772),
        (-23.677, d15, None),  # 15
        (44.02, 4.01, 1.696),
        (-154.312, 12.6, None),
        (INF, 15.55, None),
        (INF, 8.78, None),
        (-12.964, 6.3, 1.805),  # 20
        (-20.184, 0.5, None),
        (-79.437, 6.31, 1.772),
        (-26.803, d23, None),
        (25.089, 5.79, 1.733),
        (94.021, 11.28, None),  # 25
        (INF, 11.15, None),
        (-17.106, 4.02, 1.805),
        (39.895, 1.07, None),
        (-51.285, 6.3, 1.799),
        (23.544, 7.78, 1.487),  # 30
        (-10.252, 1.6, 1.761),
        (-16.281, 3.53, None),
        (-576.999, 5.72, 1.595),
        (-21.736, d34, None),
        (33.403, 2.85, 1.808),  # 35
        (73.744, 3.0, None),
        (INF, 31.74, 1.516),
        (INF, 7.5, 1.516),
        (INF, 19.5, 1.805),
        (INF, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9041848B2/example-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
