"""Camera lens, 6 elements, 24.09 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    5: (-1.0867823, 8.4925121e-05, -0.00063368879, 3.9748866e-05, 1.1784829e-05, -3.3611806e-06, 5.1150505e-07, 5.7792872e-09, -4.7493293e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.1761525, 0.00020417571, -0.00033849087, 9.1067197e-05, -1.8592588e-05, 6.2185027e-06, -4.9447108e-07, -1.5816336e-08, 3.7262411e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.7463097, 0.0018443179, -0.0013927889, 0.00028421979, -3.2450596e-05, -9.9636202e-07, 6.3377599e-07, -5.6679265e-08, 2.343747e-09, -1.153936e-10, 8.2513151e-13, -2.1214361e-14, 1.9609618e-14, 2.8407276e-15, 2.2586692e-16, 1.147923e-17, -1.3398578e-19, -1.4822994e-19, -1.777509e-20),
    10: (0.1897716, 0.0021544101, -0.0011283663, 0.00012651211, -1.0681025e-05, 1.3411412e-06, -3.0533537e-07, 3.4302728e-08, -1.4935165e-09, 1.8671721e-11, -1.2599477e-12, 6.0150785e-15, 1.7544546e-16, -3.2399074e-16, -1.0113955e-17, -1.0023839e-18, -3.1733698e-20, -1.4082113e-21, 6.4196247e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-24.72, 1.9, 1.80518),  # 1
    (-143.03, 0.2, None),
    (10.52, 4.61, 1.72916),
    (-596.1, 2.53, None),
    (-44.69, 1.2, 1.68458),  # 5
    (195.43, 1.91, None),
    (-39.26, 3.63, 1.744),
    (-12.42, 1.85, None),
    (-624.66, 3.0, 1.49023),
    (1284.95, 1.74, None),  # 10
    (-12.85, 1.0, 1.54814),
    (131.66, 7.852273, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7443612B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
