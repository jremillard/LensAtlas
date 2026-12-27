"""US12791830B2/embodiment-3: miniature camera lens, 5 elements, 0.642 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.642 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.474, None),  # 1: stop
    (6.881, 0.041, (2.0371, 61.68)),
    (1.886, 0.846, None),
    (1.151, 0.251, (1.5444, 55.82)),
    (0.604, 1.652, None),  # 5
    (-5.853, 0.936, (1.6613, 20.37)),
    (-1.467, 0.654, None),
    (3.196, 0.526, (1.6613, 20.37)),
    (1.065, 0.0, None),
    (1.065, 1.107, (1.5444, 55.82)),  # 10
    (-1.593, 1.316, None),
    (INF, 0.21, (1.5233, 54.52)),
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-1.0353, 1.8704e-01, -2.1132e-01, 4.0142e-01, -5.835e-01, 4.2784e-01, -1.7345e-01, 4.024e-02, -5.0363e-03, 2.6445e-04),
    5: (-1.7361, 8.6073e-01, -6.376e-01, 8.563e-01, -2.8713e+00, 4.1012e+00, -2.9435e+00, 1.1486e+00, -2.3259e-01, 1.906e-02),
    6: (12.317, 3.4403e-02, -6.7779e-02, 1.866e-01, -2.8726e-01, 2.2606e-01, -7.4052e-02, -5.4785e-03, 9.218e-03, -1.6436e-03),
    7: (-4.3726, -7.6727e-03, -8.9239e-03, 7.7673e-02, -2.0506e-01, 2.8341e-01, -2.2538e-01, 1.0432e-01, -2.6455e-02, 2.7801e-03),
    8: (-9.3377, 3.4453e-01, 8.9329e-02, -5.1147e+00, 3.6884e+01, -1.7401e+02, 5.6008e+02, -1.1727e+03, 1.4271e+03, -7.5746e+02),
    9: (-0.14016, 1.2694e+00, -1.2498e+00, -2.9917e+00, 2.1731e+01, -9.8074e+01, 3.083e+02, -5.6756e+02, 5.4754e+02, -2.1929e+02),
    10: (-0.14016, 1.2694e+00, -1.2498e+00, -2.9917e+00, 2.1731e+01, -9.8074e+01, 3.083e+02, -5.6756e+02, 5.4754e+02, -2.1929e+02),
    11: (-2.0931, 1.0438e-01, -5.8558e-01, 4.6533e+00, -2.095e+01, 5.9941e+01, -1.1065e+02, 1.2951e+02, -8.7937e+01, 2.6606e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12791830B2/embodiment-3")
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
