"""US11493735B2/example-10: miniature camera lens, 9 elements, 5.84 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.84 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.642, 0.629, (1.5443, 55.9)),  # 1
    (46.039, 0.041, None),  # 2: stop
    (4.205, 0.276, (1.6707, 19.2)),
    (2.727, 0.423, None),
    (14.331, 0.541, (1.5443, 55.9)),  # 5
    (-12.225, 0.133, None),
    (-8.536, 0.371, (1.5443, 55.9)),
    (-10.579, 0.199, None),
    (-13.959, 0.261, (1.5443, 55.9)),
    (-19.537, 0.048, None),  # 10
    (-16.413, 0.326, (1.5443, 55.9)),
    (-4.984, 0.075, None),
    (-3.94, 0.282, (1.6707, 19.2)),
    (-3.835, 0.188, None),
    (-13.284, 0.867, (1.5443, 55.9)),  # 15
    (-21.596, 0.544, None),
    (58.904, 0.756, (1.5443, 55.9)),
    (2.509, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.569, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.02946, -2.414e-03, -1.476e-03, 1.147e-03, -1.047e-03, 3.172e-04, 5.786e-05, -3.563e-05),
    2: (0.0, -2.029e-02, 2.757e-02, -1.936e-02, 6.617e-03, -6.415e-04, 3.282e-05, -7.095e-05),
    3: (-5.839, -3.575e-02, 3.159e-02, -2.252e-02, 6.899e-03, 2.712e-03, -2.118e-03, 2.724e-04),
    4: (-9.739, 2.775e-02, -2.748e-02, 1.895e-02, -8.714e-03, 2.993e-03, 8.421e-04, -4.242e-04),
    5: (0.0, -6.497e-03, -1.258e-02, 1.002e-02, -9.991e-03, 4.375e-03, 5.305e-04, -2.52e-04),
    6: (0.0, -3.237e-02, -2.267e-02, -9.052e-04, 2.506e-03, 2.994e-04, 2.822e-04, -8.216e-05),
    7: (0.0, -4.339e-02, -1.936e-02, 2.954e-03, 1.02e-03, 2.133e-03, 9.657e-04, -6.03e-04),
    8: (0.0, -2.931e-02, -1.789e-02, 2.11e-03, 4.238e-03, 5.366e-04, -5.164e-04, 2.962e-05),
    9: (0.0, 9.378e-03, -3.722e-02, 1.99e-03, -9.857e-04, 1.461e-04, 4.419e-04, -1.167e-04),
    10: (0.0, -4.611e-02, -1.436e-02, -9.862e-04, 1.772e-03, -8.63e-05, -2.012e-04, 1.116e-04),
    11: (0.0, -7.857e-02, -6.208e-03, 7.987e-03, 5.474e-04, 1.42e-05, 4.518e-05, -5.395e-05),
    12: (0.0, -1.451e-02, 2.153e-03, -1.708e-03, 5.78e-04, 1.555e-04, 5.169e-06, -1.834e-05),
    13: (1.521, -2.842e-02, 3.085e-02, -1.573e-02, 5.429e-03, -1.068e-03, 1.013e-04, -1.891e-06),
    14: (-10.06, -3.274e-02, 2.266e-02, -1.104e-02, 3.533e-03, -5.366e-04, 2.226e-05, 1.472e-06),
    15: (0.5888, 2.704e-02, -1.264e-02, -5.524e-04, 3.093e-04, -8.448e-05, 3.514e-05, -4.269e-06),
    16: (0.0, 1.472e-02, -3.381e-03, -6.772e-04, 1.978e-04, -1.328e-05, -3.522e-09, 2.025e-08),
    17: (9.633, -7.755e-02, 1.766e-02, -2.254e-03, 2.147e-04, -1.489e-05, 6.408e-07, -1.349e-08),
    18: (-4.676, -5.161e-02, 1.437e-02, -2.859e-03, 3.574e-04, -2.62e-05, 1.027e-06, -1.664e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493735B2/example-10")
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
