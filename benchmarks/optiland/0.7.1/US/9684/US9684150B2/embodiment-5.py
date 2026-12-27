"""US9684150B2/embodiment-5: miniature camera lens, 5 elements, 2.208 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.208 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.052, None),  # 1: stop
    (3.115213466, 0.478, (1.544, 55.53)),
    (-2.816045023, 0.0, None),
    (INF, 0.026, None),
    (4.175837038, 0.25, (1.636, 23.89)),  # 5
    (1.224904538, 0.128, None),
    (2.446900118, 0.463, (1.544, 55.53)),
    (135.7577408, 0.135, None),
    (-1.445858148, 0.597, (1.544, 55.53)),
    (-0.690709966, 0.025, None),  # 10
    (0.846414147, 0.32, (1.642, 22.46)),
    (0.502380913, 0.391, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-89.99882, 4.250502e-01, -1.879788e+00, 5.717732e+00, -1.15925e+01, 2.216392e+01, -4.468135e+01, 2.44192e+01, 3.562005e+01),
    3: (8.475342, 2.052782e-01, 1.148658e-01, -4.691372e+00, 1.01235e+01, -6.686096e+00, -3.424434e+00, 3.663105e+00, 0.0),
    5: (-88.23128, -1.702864e-01, 4.757948e-01, -4.028659e+00, 1.793327e+00, 7.815489e+00, -3.152712e+00, -1.030583e+01, 0.0),
    6: (-6.716217, -4.154931e-01, 1.337415e+00, -3.258356e+00, -1.387396e+00, 1.312269e+01, -1.267465e+01, 2.111782e+00, 0.0),
    7: (-73.27785, 4.681922e-02, -1.178816e+00, 4.874982e+00, -1.553189e+01, 2.502227e+01, -1.545791e+01, 1.356465e+00, 0.0),
    8: (-89.98098, -2.016512e-01, 5.16871e-01, -1.000841e+00, 9.876487e-02, 9.056878e-01, -6.246901e-01, 1.157762e-01, 0.0),
    9: (0.7414423, 4.225488e-01, -5.676837e-01, 2.160569e+00, -4.998174e+00, 6.419815e+00, -4.186805e+00, 1.123191e+00, 0.0),
    10: (-2.604345, -3.502765e-01, 1.548773e+00, -4.665547e+00, 8.037296e+00, -7.398381e+00, 3.633115e+00, -7.52542e-01, 0.0),
    11: (-8.234021, 5.410736e-02, -2.798837e-01, -1.158842e-01, 6.866828e-01, -7.385909e-01, 3.495183e-01, -6.299377e-02, 0.0),
    12: (-3.995475, -8.210487e-02, -1.082485e-01, 1.433799e-01, -7.155699e-02, 1.002214e-02, 3.401108e-03, -9.603108e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9684150B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
