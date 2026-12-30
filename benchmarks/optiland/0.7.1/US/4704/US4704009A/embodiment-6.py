"""Projection television lens, 107.947 mm F/1.15, embodiment 6. Optiland 0.7.1.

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
    1: (19486.2, -8.92777e-09, 1.24915e-12, -1.63183e-15, 7.66087e-20),
    2: (171.83, 8.53453e-08, 1.90773e-11, -4.03086e-15, 3.42392e-19),
    3: (-0.0994145, -1.25888e-07, 3.58961e-11, -1.61421e-14, 2.25431e-18),
    4: (-1014.5, 5.12807e-07, 2.0909e-13, 3.33912e-15, 2.10826e-18),
    7: (-0.16264, -3.68723e-06, 2.97716e-09, -1.72839e-12, 2.25205e-16),
    8: (-153904.0, -6.93351e-07, 9.27006e-10, -3.94031e-13, 6.08675e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16398.1, 5.0, 1.49383),  # 1
    (1137.444, 112.0, None),
    (66.306, 25.7, 1.49383),
    (862.016, 11.15, None),
    (244.021, 13.79, 1.59143),  # 5
    (-216.833, 52.71, None),
    (-55.657, 4.0, 1.49383),
    (2160.371, 24.97, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-6")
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
