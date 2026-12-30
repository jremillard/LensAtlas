"""Projection television lens, 109.777 mm F/1.15, embodiment 8. Optiland 0.7.1.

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
    1: (6176.11, -5.29692e-08, -4.16941e-12, -2.52947e-15, 1.45964e-19),
    2: (171.83, 1.49753e-08, 4.54207e-12, -3.92648e-15, 2.01987e-19),
    3: (-0.0994145, -9.15626e-08, 3.44734e-11, -1.58656e-14, 7.0983e-19),
    4: (-1014.5, 4.06665e-07, -2.75475e-11, -5.21818e-15, 2.00138e-18),
    7: (-0.16264, -3.19564e-06, 2.35554e-09, -1.29075e-12, 2.66089e-16),
    8: (-153904.0, -8.33234e-07, 1.08978e-09, -4.28388e-13, 6.10697e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6624.967, 5.0, 1.49383),  # 1
    (1295.518, 112.0, None),
    (67.553, 26.67, 1.49383),
    (700.262, 28.17, None),
    (102.267, 13.7, 1.59143),  # 5
    (INF, 40.56, None),
    (-54.823, 4.0, 1.49383),
    (-844.766, 26.95, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-8")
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
