"""Projection television lens, 106.333 mm F/1.15, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (57945.5, -6.18619e-09, 2.79437e-13, -1.46662e-15, 3.73496e-20),
    2: (171.83, 7.84608e-08, 2.02139e-11, -4.496e-15, 3.28235e-19),
    3: (-0.0994145, -1.30086e-07, 2.53125e-11, -1.72662e-14, 2.53377e-18),
    4: (-1014.5, 5.34556e-07, -2.62827e-12, 3.29229e-15, 2.4211e-18),
    7: (-0.16264, -4.30942e-06, 3.06271e-09, -1.86265e-12, 2.21247e-16),
    8: (-153904.0, -9.26936e-07, 8.96134e-10, -3.61631e-13, 5.35283e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22696.2, 8.4, 1.49383),  # 1
    (1098.573, 112.0, None),
    (65.412, 24.91, 1.49383),
    (931.499, 7.7, None),
    (347.0, 14.0, 1.59143),  # 5
    (-198.394, 58.61, None),
    (-56.705, 4.0, 1.49383),
    (2034.267, 21.17, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-7")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
