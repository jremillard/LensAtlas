"""Projection television lens, 98.082 mm F/1.2, embodiment 1. Optiland 0.7.1.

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
    1: (-105.082, 7.63139e-08, 1.51074e-11, -5.37271e-15, 1.40373e-19),
    2: (-0.0438641, 1.98038e-07, 4.97534e-11, -1.0539e-14, 5.96385e-19),
    3: (-0.194627, -8.07044e-08, 2.13916e-11, -1.53137e-14, 4.36742e-18),
    4: (-1014.49, 5.85368e-07, 6.58807e-12, 7.00464e-15, 2.12344e-18),
    7: (-0.247037, -5.51369e-06, 3.74904e-09, -2.06537e-12, 1.23146e-16),
    8: (-153904.0, -9.85118e-07, 8.87484e-10, -3.41061e-13, 4.76382e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1280.017, 8.74, 1.49383),  # 1
    (788.351, 111.906, None),
    (63.65, 21.54, 1.49383),
    (1059.977, 9.1, None),
    (352.492, 12.72, 1.59143),  # 5
    (-174.508, 59.39, None),
    (-55.751, 5.89, 1.49383),
    (-1396.607, 17.7, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-1")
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
