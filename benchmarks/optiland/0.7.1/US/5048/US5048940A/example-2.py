"""Projection television lens with liquid cooling, 136.05 mm F/1.2, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.16705e-07, -7.36454e-11, -1.21618e-14, -9.43824e-18),
    12: (0.0, 3.70354e-09, 1.22335e-11, 1.46884e-15, 2.3427e-18),
    13: (-0.542527, 5.33484e-09, 1.11594e-11, 6.57146e-14, -1.46494e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (193.583, 13.0, 1.72391),  # 1
    (10295.77, 1.0, None),
    (82.482, 15.3, 1.69661),
    (196.607, 7.0, None),
    (1438.919, 4.4, 1.73429),  # 5
    (74.611, 53.0, None),
    (96.269, 27.0, 1.60549),
    (-178.347, 8.3, None),
    (-161.709, 3.5, 1.58975),
    (-424.825, 34.95, None),  # 10
    (421.195, 5.0, 1.4941),
    (-342.616, 33.12, None),
    (-74.799, 3.5, 1.58975),
    (INF, 16.0, 1.41),
    (INF, 7.0, 1.54212),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5048940A/example-2")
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
