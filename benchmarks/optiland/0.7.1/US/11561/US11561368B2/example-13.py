"""US11561368B2/example-13: miniature camera lens, 9 elements, 5.77 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.77 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.369, 0.6, (1.5443, 55.9)),  # 1: stop
    (2.388, 0.078, None),
    (2.501, 0.602, (1.5443, 55.9)),
    (154.476, 0.03, None),
    (7.485, 0.25, (1.6707, 19.2)),  # 5
    (3.386, 0.394, None),
    (12.473, 0.487, (1.5443, 55.9)),
    (-29.859, 0.074, None),
    (-17.222, 0.25, (1.5443, 55.9)),
    (-25.283, 0.389, None),  # 10
    (-4.356, 0.25, (1.5443, 55.9)),
    (-4.776, 0.029, None),
    (-21.504, 0.595, (1.5443, 55.9)),
    (-35.816, 0.03, None),
    (5.303, 0.636, (1.6707, 19.2)),  # 15
    (5.486, 0.294, None),
    (3.413, 0.905, (1.5443, 55.9)),
    (2.167, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.716, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8426, -1.679e-04, 5.341e-03, -8.565e-03, 7.177e-03, -3.533e-03, 8.205e-04, -7.63e-05),
    2: (-2.446, -2.874e-02, -9.373e-03, -4.613e-04, 1.189e-03, -2.766e-04, 6.4e-04, -1.985e-04),
    3: (-0.005311, -4.693e-02, -1.46e-02, 2.168e-03, 4.107e-04, 1.743e-03, -3.03e-04, -4.142e-05),
    4: (0.0, 3.101e-03, -1.012e-02, 9.308e-04, 3.839e-03, -2.026e-03, 3.271e-04, 7.016e-05),
    5: (-9.08, 2.34e-03, 6.458e-03, -8.3e-03, 4.556e-03, -3.434e-03, 1.767e-03, -2.983e-04),
    6: (-1.895, -1.084e-03, 1.319e-02, -6.939e-03, -3.067e-04, 1.125e-03, 2.653e-04, -1.617e-04),
    7: (65.34, -1.483e-02, -1.544e-02, 9.053e-03, -4.083e-03, -1.47e-03, 1.442e-03, -3.503e-04),
    8: (0.0, -3.476e-02, -1.32e-02, 9.682e-05, -3.487e-04, 9.62e-04, -1.658e-04, -4.826e-05),
    9: (0.0, -6.196e-02, 2.102e-03, 1.607e-03, 2.185e-03, -3.882e-04, 6.484e-05, -2.31e-05),
    10: (0.0, -4.852e-02, -1.03e-02, 1.77e-02, -7.819e-03, 1.971e-03, -2.355e-04, 2.062e-05),
    11: (0.0, -5.354e-02, 3.098e-03, -4.815e-04, 1.935e-03, -3.967e-04, 7.67e-05, -8.05e-06),
    12: (0.0, -3.63e-02, -1.211e-02, 1.864e-02, -7.855e-03, 1.811e-03, -2.306e-04, 1.577e-05),
    13: (0.0, 1.542e-02, -1.863e-02, 6.301e-03, -2.041e-03, 4.547e-04, -8.062e-05, 4.155e-06),
    14: (0.0, 1.164e-02, -1.226e-02, 6.42e-05, 1.175e-03, -2.711e-04, 2.025e-05, -4.595e-07),
    15: (0.0, -1.173e-03, -2.283e-02, 8.715e-03, -1.983e-03, 2.883e-04, -2.249e-05, 4.324e-07),
    16: (-0.9262, -1.003e-02, -1.149e-02, 4.312e-03, -8.297e-04, 9.13e-05, -5.278e-06, 1.133e-07),
    17: (-13.86, -5.119e-02, -3.779e-03, 3.73e-03, -6.152e-04, 4.582e-05, -1.616e-06, 2.153e-08),
    18: (-5.0, -3.629e-02, 5.914e-03, -6.742e-04, 5.258e-05, -2.512e-06, 6.238e-08, -5.719e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-13")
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
