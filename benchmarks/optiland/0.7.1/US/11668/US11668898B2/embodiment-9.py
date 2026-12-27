"""US11668898B2/embodiment-9: wide-angle lens, 5 elements, 2.82 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.82 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.167, None),  # 1: stop
    (1.039, 0.297, (1.544, 56)),
    (2.168, 0.194, None),
    (-14.032, 0.252, (1.544, 56)),
    (-4.102, -0.012, None),  # 5
    (INF, 0.189, None),
    (-4.235, 0.305, (1.705, 14)),
    (60.964, 0.25, None),
    (5.479, 0.411, (1.566, 37.4)),
    (-3.562, 0.507, None),  # 10
    (2.476, 0.494, (1.55, 50)),
    (0.944, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-11.197, 1.2531e+00, -4.059e+00, 1.4646e+01, -3.4418e+01, 4.6549e+01, -2.3286e+01, 0.0, 0.0, 0.0),
    3: (0.0, 5.1316e-02, 4.1429e-01, -4.6435e+00, 3.2379e+01, -1.1233e+02, 1.8386e+02, -7.9159e+01, 0.0, 0.0),
    4: (0.0, -1.7054e-01, 2.6972e-01, -4.7899e+00, 2.9818e+01, -9.1919e+01, 1.3636e+02, -4.9477e+01, 0.0, 0.0),
    5: (0.0, -1.6746e-01, -3.7239e+00, 6.8214e+01, -6.9368e+02, 4.2454e+03, -1.5966e+04, 3.6188e+04, -4.5321e+04, 2.4102e+04),
    7: (0.0, -6.1553e-01, 1.5485e+00, -7.8583e+00, 2.5508e+01, -6.1822e+01, 1.4019e+02, -3.0764e+02, 4.8228e+02, -3.6207e+02),
    8: (0.0, -5.6837e-01, 1.5768e+00, -5.0209e+00, 1.3967e+01, -3.2221e+01, 5.5209e+01, -6.1193e+01, 3.8086e+01, -1.0029e+01),
    9: (0.0, -5.0917e-01, 1.1734e+00, -3.0171e+00, 7.1499e+00, -1.181e+01, 1.24e+01, -7.8988e+00, 2.7666e+00, -4.0604e-01),
    10: (4.1397, -4.3761e-01, 9.1711e-01, -1.884e+00, 3.2997e+00, -3.4552e+00, 2.103e+00, -7.4182e-01, 1.4147e-01, -1.1304e-02),
    11: (0.0, -8.7377e-01, 5.4455e-01, -6.1818e-02, -8.299e-02, 4.9013e-02, -1.3113e-02, 1.9524e-03, -1.568e-04, 5.3175e-06),
    12: (-4.411, -3.158e-01, 2.7888e-01, -1.678e-01, 6.5399e-02, -1.6128e-02, 2.3903e-03, -1.9237e-04, 6.3662e-06, 5.7088e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
