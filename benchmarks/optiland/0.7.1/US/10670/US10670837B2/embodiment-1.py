"""US10670837B2/embodiment-1: miniature camera lens, 7 elements, 4.29 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.29 / 1.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.469, None),  # 1: stop
    (2.06, 0.653, (1.545, 56)),
    (29.812, 0.038, None),
    (9.592, 0.2, (1.614, 26)),
    (3.46, 0.506, None),  # 5
    (-44.098, 0.335, (1.669, 19.5)),
    (49.061, 0.178, None),
    (-16.387, 0.677, (1.544, 56)),
    (-2.604, 0.065, None),
    (2.256, 0.201, (1.584, 28.2)),  # 10
    (1.688, 0.48, None),
    (7.409, 0.485, (1.544, 56)),
    (-13.227, 0.89, None),
    (-23.424, 0.475, (1.566, 37.4)),
    (2.231, 0.28, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.089, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1822, -1.0097e-03, 8.3411e-03, -1.1333e-02, 8.4114e-03, -2.2674e-03, 0.0, 0.0),
    3: (-54.202, -5.2454e-02, 1.2815e-01, -1.3596e-01, 8.1635e-02, -2.6408e-02, 3.4945e-03, 0.0),
    4: (-22.678, -9.1741e-02, 1.8725e-01, -1.7844e-01, 9.2284e-02, -2.2687e-02, 2.0759e-03, 0.0),
    5: (-20.102, 1.483e-02, 3.24e-02, -2.3782e-02, 6.083e-03, -2.2436e-03, 2.7525e-03, 0.0),
    6: (90.0, -7.1391e-02, -1.77e-02, 3.2496e-02, -3.6513e-02, 1.5373e-02, 0.0, 0.0),
    7: (-90.0, -6.6588e-02, 2.3424e-02, -2.8906e-02, 1.2792e-02, -4.1319e-05, 0.0, 0.0),
    8: (4.6704, -8.1182e-04, 2.7519e-02, -4.16e-02, 1.7891e-02, -2.3804e-03, 0.0, 0.0),
    9: (-3.3605, 4.1084e-02, -3.8095e-02, 1.4677e-02, -5.1266e-03, 8.731e-04, 0.0, 0.0),
    10: (-11.722, 2.4954e-02, -2.6051e-02, 6.6617e-03, -1.1727e-03, 9.9519e-05, 0.0, 0.0),
    11: (-7.6491, 1.3158e-02, -1.6829e-02, 4.0937e-03, -4.1427e-04, 1.5333e-05, 0.0, 0.0),
    12: (-18.251, 4.6589e-02, -3.1023e-02, 8.9572e-03, -1.5449e-03, 1.6413e-04, -9.7957e-06, 2.4881e-07),
    13: (-17.885, 5.9671e-02, -2.9986e-02, 8.1869e-03, -1.4171e-03, 1.5328e-04, -9.2732e-06, 2.3589e-07),
    14: (43.728, -8.5522e-02, 1.8647e-02, -1.4799e-03, 4.1805e-05, 0.0, 0.0, 0.0),
    15: (-8.6029, -3.3037e-02, 6.9073e-03, -7.732e-04, 2.2106e-05, 1.736e-06, -8.9684e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670837B2/embodiment-1")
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
