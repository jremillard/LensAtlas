"""US10895718B2/embodiment-10: wide-angle lens, 7 elements, 4.39 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.39 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.819, 0.297, (1.545, 56.1)),  # 1
    (-3.364, 0.406, None),
    (INF, -0.386, None),  # 3: stop
    (1.88, 0.437, (1.544, 56)),
    (2.158, 0.437, None),  # 5
    (14.698, 0.862, (1.544, 56)),
    (-4.901, -0.342, None),
    (INF, 0.38, None),
    (7.216, 0.3, (1.688, 18.7)),
    (7.447, 0.635, None),  # 10
    (-4.111, 0.316, (1.66, 20.4)),
    (-9.605, 0.147, None),
    (-3.848, 1.05, (1.544, 56)),
    (-1.009, 0.157, None),
    (8.279, 0.613, (1.544, 56)),  # 15
    (1.043, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-30.293, 2.9191e-02, -3.6912e-03, 5.0128e-03, -2.249e-03, 5.4805e-04, -5.2958e-05, 0.0, 0.0, 0.0),
    2: (-39.37, 1.9004e-02, 1.9745e-02, -5.8299e-03, 4.7556e-04, 6.9881e-04, -1.1229e-04, 0.0, 0.0, 0.0),
    4: (0.78587, -2.6536e-02, -4.6563e-02, 9.3571e-02, -9.914e-02, 5.3124e-02, -1.2249e-02, 0.0, 0.0, 0.0),
    5: (-3.4965, -3.9238e-02, 7.2581e-02, -5.1161e-02, 1.672e-02, 5.1817e-03, -3.0005e-03, 0.0, 0.0, 0.0),
    6: (-63.896, -1.2101e-02, 7.113e-03, -2.9121e-02, 2.9553e-02, -1.912e-02, 4.7231e-03, 0.0, 0.0, 0.0),
    7: (-0.36935, -2.87e-01, 4.9253e-01, -6.1429e-01, 4.7235e-01, -2.2027e-01, 5.6596e-02, -6.1501e-03, 0.0, 0.0),
    9: (-90.0, -2.3325e-01, 3.5449e-01, -4.3326e-01, 3.3298e-01, -1.6232e-01, 4.6678e-02, -6.0083e-03, 0.0, 0.0),
    10: (-32.732, -3.767e-02, -9.5576e-03, 2.6482e-02, -2.8808e-02, 1.4474e-02, -3.4294e-03, 3.2179e-04, 0.0, 0.0),
    11: (3.269, -4.9677e-02, 7.134e-03, -4.1483e-02, 5.3766e-02, -3.5869e-02, 1.3823e-02, -2.7438e-03, 2.165e-04, 0.0),
    12: (14.117, -3.4016e-02, -3.0959e-02, 1.9042e-02, -5.0696e-03, 3.4771e-04, 1.9017e-04, -3.135e-05, 0.0, 0.0),
    13: (-0.24134, -1.547e-02, -2.291e-02, 8.7815e-03, 7.6323e-03, -5.8931e-03, 1.6048e-03, -1.9839e-04, 9.3141e-06, 0.0),
    14: (-3.7837, -1.1258e-01, 7.2358e-02, -4.4982e-02, 2.0127e-02, -5.0344e-03, 6.8662e-04, -4.8079e-05, 1.3509e-06, 0.0),
    15: (-16.856, -4.7607e-02, 1.4734e-02, -3.9991e-03, 7.7414e-04, -9.5254e-05, 7.3248e-06, -3.4241e-07, 8.9165e-09, -9.93e-11),
    16: (-5.2946, -2.5947e-02, 6.6769e-03, -1.4254e-03, 2.1509e-04, -2.2405e-05, 1.5471e-06, -6.7036e-08, 1.6428e-09, -1.729e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895718B2/embodiment-10")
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
