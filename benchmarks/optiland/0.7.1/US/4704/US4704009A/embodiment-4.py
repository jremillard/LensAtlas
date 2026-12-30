"""Projection television lens, 106.039 mm F/1.15, embodiment 4. Optiland 0.7.1.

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
    1: (-105.058, -2.14658e-09, 3.96503e-13, -1.36503e-15, 4.71382e-20),
    2: (171.773, 6.0305e-08, 2.1265e-11, -4.58825e-15, 3.19582e-19),
    3: (-0.099413, -5.08379e-08, 2.23594e-11, -1.49012e-14, 4.30892e-18),
    4: (-1014.5, 5.56705e-07, 5.865e-12, 5.4357e-15, 2.10615e-18),
    7: (-0.162178, -5.0057e-06, 3.29928e-09, -1.78049e-12, 2.8415e-16),
    8: (-153904.0, -1.39105e-06, 1.1109e-09, -3.55644e-13, 4.53993e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4087.131, 8.91, 1.49383),  # 1
    (1179.832, 112.0, None),
    (66.561, 21.3, 1.49383),
    (1055.444, 13.42, None),
    (339.916, 13.6, 1.59143),  # 5
    (-190.262, 57.63, None),
    (-54.495, 4.0, 1.49383),
    (2316.795, 18.94, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-4")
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
