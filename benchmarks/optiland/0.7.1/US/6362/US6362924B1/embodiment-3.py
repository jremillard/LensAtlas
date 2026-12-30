"""Zoom viewfinder, angular magnification 0.414 to 1.489. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (12.2714, 0.9495, 9.0414),
    2: (4.5453, 11.2402, 6.4768),
    3: (0.5096, 0.6521, 21.1003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-40.32528, 0.00022085, -3.3266e-06, -2.0138e-06, 1.0268e-07),
    4: (-0.58046, 0.00022526, -9.5613e-06, 1.7429e-06, -5.5168e-08),
    5: (-0.4614, 0.00035151, -2.7913e-06, 2.3182e-07, 5.5973e-09),
    8: (-1.562595, -5.6471e-05, -1.5538e-06, 1.8914e-08, -2.0358e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-9.8883, 0.75, 1.58364),  # 1
        (32.5607, d2, None),
        (13.5074, 2.3438, 1.49023),
        (-7.8656, d4, None),
        (5.4561, 2.8121, 1.49023),  # 5
        (4.6588, d6, None),
        (28.125, 24.8438, 1.49023),
        (-8.2804, 15.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6362924B1/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
table = rows(*POSITIONS[1])
out["fo_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:6], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
