"""Compact projection television lens of three lenses, 102.382 mm F/1.03. Optiland 0.7.1.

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
    1: (-0.0264181, -2.56344e-07, 1.91073e-11, -6.35407e-14, 2.16835e-17),
    2: (0.0, 3.84028e-07, 3.86106e-11, 1.36346e-14, 1.89686e-17),
    5: (-0.103266, -6.24963e-06, 1.50264e-09, 3.92315e-12, -2.19525e-15),
    6: (0.0, -5.9358e-06, 3.49243e-09, -9.4902e-13, 6.63995e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.765, 27.5, 1.49383),  # 1
    (477.615, 42.9, None),
    (184.134, 10.0, 1.59143),
    (-177.317, 33.98, None),
    (-40.331, 4.0, 1.49383),  # 5
    (1499.777, 11.45, None),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-2")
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
