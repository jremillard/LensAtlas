"""US8854746B2/embodiment-1: miniature camera lens, 5 elements, 3.73 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.73 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (1.844, 0.635, (1.544, 55.9)),
    (-24.259, 0.161, None),
    (-6.882, 0.24, (1.65, 21.4)),
    (5.667, 0.203, None),  # 5
    (3.807, 0.547, (1.535, 55.7)),
    (-22.564, 0.447, None),
    (-1.578, 0.371, (1.614, 25.6)),
    (-1.364, 0.154, None),
    (3.834, 0.99, (1.64, 23.3)),  # 10
    (1.519, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.448, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.4121, 1.2093e-01, -8.4032e-02, 1.0925e-01, -1.8041e-01, 1.7662e-01, -8.4454e-02, 0.0),
    3: (-90.0, -1.3185e-02, 2.192e-02, -7.7627e-02, 6.6639e-02, -1.3382e-01, 7.0479e-02, 0.0),
    4: (-9.1845, -6.5661e-02, 2.216e-01, -4.3882e-01, 4.8761e-01, -4.5115e-01, 2.0069e-01, 0.0),
    5: (15.146, -1.7547e-01, 3.6264e-01, -6.1553e-01, 6.2209e-01, -4.0012e-01, 1.2886e-01, 0.0),
    6: (-58.887, -5.8649e-02, -1.0726e-01, 1.5177e-01, -1.767e-01, 7.7825e-02, 0.0, 0.0),
    7: (20.0, -5.2885e-02, -9.1217e-02, 6.6376e-02, -2.9937e-02, 8.1273e-04, 0.0, 0.0),
    8: (-17.605, -3.9298e-01, 7.3642e-01, -1.5232e+00, 1.6491e+00, -8.4285e-01, 1.6342e-01, 0.0),
    9: (-8.8958, -5.1236e-01, 8.1986e-01, -1.1583e+00, 9.6605e-01, -3.9797e-01, 6.5946e-02, 0.0),
    10: (-1.3912, -3.8394e-01, 4.1315e-01, -4.6517e-01, 3.8632e-01, -1.9843e-01, 5.3782e-02, -5.767e-03),
    11: (-7.9626, -7.2477e-02, 2.6529e-02, -8.5693e-03, 1.9673e-03, -3.3717e-04, 3.4763e-05, -1.4739e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8854746B2/embodiment-1")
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
