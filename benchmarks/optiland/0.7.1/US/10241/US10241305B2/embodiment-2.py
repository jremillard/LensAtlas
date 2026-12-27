"""US10241305B2/embodiment-2: miniature camera lens, 6 elements, 3.57 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.57 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.53, 0.473, (1.544, 55.9)),
    (3.645, 0.174, None),
    (2.527, 0.22, (1.639, 23.5)),
    (1.946, 0.222, None),  # 5
    (INF, 0.049, None),
    (8.073, 0.599, (1.544, 55.9)),
    (-2.081, 0.081, None),
    (-1.615, 0.28, (1.671, 19.3)),
    (-5.614, 0.237, None),  # 10
    (5.097, 0.582, (1.671, 19.3)),
    (-2.069, 0.182, None),
    (-41.579, 0.39, (1.639, 23.5)),
    (1.201, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.81343, -2.6567e-02, -6.5051e-03, 6.1085e-04, -2.4073e-02, 2.0996e-02, -6.8207e-03, 0.0),
    3: (-17.102, -7.9941e-02, 1.0733e-01, -9.4517e-02, 7.31e-02, -2.8356e-02, 1.4325e-02, 0.0),
    4: (-40.952, -4.6122e-02, -4.781e-01, 1.3263e+00, -1.6096e+00, 9.8794e-01, -2.5707e-01, 0.0),
    5: (-16.551, 1.3618e-02, -3.1556e-01, 9.2293e-01, -1.0129e+00, 5.6721e-01, -1.1929e-01, 0.0),
    7: (9.086, -4.6806e-02, -4.9427e-02, -7.8684e-02, 2.2727e-01, -2.2649e-01, 9.4615e-02, 0.0),
    8: (-1.1824, 2.1261e-01, -8.2289e-01, 1.2845e+00, -9.7727e-01, 3.1434e-01, -2.7514e-02, 0.0),
    9: (-1.2211, 2.1248e-01, -7.9203e-01, 1.4419e+00, -1.0643e+00, 2.0574e-01, 1.2284e-01, -5.1565e-02),
    10: (7.1649, -8.2776e-02, -2.4555e-01, 6.8582e-01, -7.4357e-01, 4.5664e-01, -1.503e-01, 2.0113e-02),
    11: (-1.7085, -1.8818e-02, -1.7507e-01, 5.2411e-02, 8.3845e-02, -8.4125e-02, 2.77e-02, -2.8604e-03),
    12: (-19.292, 6.6513e-02, -1.9478e-01, 1.2264e-02, 1.0633e-01, -6.5224e-02, 1.554e-02, -1.3611e-03),
    13: (-1.0, -2.5665e-01, -7.1654e-02, 1.3759e-01, -3.9309e-02, -1.568e-03, 2.194e-03, -2.5254e-04),
    14: (-7.1753, -2.0165e-01, 1.2849e-01, -5.3004e-02, 1.3833e-02, -2.2381e-03, 2.0044e-04, -7.3533e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-2")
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
