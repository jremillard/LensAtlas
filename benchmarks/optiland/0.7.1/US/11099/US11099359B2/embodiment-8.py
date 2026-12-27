"""US11099359B2/embodiment-8: miniature camera lens, 5 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4039, None),  # 1: stop
    (1.7126, 0.8051, (1.546, 54.11)),
    (15.3275, 0.0786, None),
    (-22.105, 0.212, (1.666, 20.37)),
    (9.7316, 0.3277, None),  # 5
    (INF, 0.448, (1.666, 20.37)),
    (INF, 0.3732, None),
    (-3.7149, 0.5632, (1.546, 54.11)),
    (-1.6461, 0.03, None),
    (10.0653, 0.3918, (1.666, 20.37)),  # 10
    (28.6734, 0.1891, None),
    (3.283, 0.4, (1.546, 54.11)),
    (1.1099, 0.5368, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4244, None),  # 15
    (INF, -0.007844, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7933, 1.8599e-02, -1.2424e-02, 6.5122e-02, -1.5045e-01, 1.7822e-01, -1.1629e-01, 3.4385e-02, -3.3465e-03, 0.0),
    3: (-0.6, -9.1333e-02, 2.3837e-02, 2.9578e-01, -8.2563e-01, 1.0316e+00, -7.0286e-01, 2.537e-01, -3.8346e-02, 0.0),
    4: (-0.6, -1.2768e-01, 2.7587e-01, -9.1647e-02, -3.2963e-01, 5.4731e-01, -3.277e-01, 7.3365e-02, 0.0, 0.0),
    5: (-65.1185, -6.7622e-02, 1.5165e-01, 4.1722e-01, -2.2143e+00, 4.6568e+00, -5.2854e+00, 3.1923e+00, -8.007e-01, 0.0),
    6: (21.8465, -1.759e-01, 2.4069e-01, -1.1071e+00, 2.6931e+00, -3.6866e+00, 2.6536e+00, -7.7757e-01, 0.0, 0.0),
    7: (-14.7928, -9.693e-02, -2.5034e-02, 1.3959e-01, -3.6611e-01, 4.9966e-01, -3.5552e-01, 1.2999e-01, -1.9543e-02, 0.0),
    8: (-0.27, -2.3661e-02, -3.7983e-02, 4.3244e-01, -1.1195e+00, 1.3817e+00, -9.2197e-01, 3.2483e-01, -4.7861e-02, 0.0),
    9: (-0.8437, -4.4043e-02, 1.6021e-01, -2.9961e-01, 3.7456e-01, -3.1254e-01, 1.6183e-01, -4.4906e-02, 5.009e-03, 0.0),
    10: (-6.0, 1.4426e-01, -1.99e-01, -1.1793e-01, 3.9305e-01, -3.7304e-01, 1.8654e-01, -5.3012e-02, 8.2102e-03, -5.4658e-04),
    11: (-6.0, 4.2519e-01, -7.8714e-01, 7.235e-01, -4.2764e-01, 1.673e-01, -4.2834e-02, 6.8792e-03, -6.2606e-04, 2.4507e-05),
    12: (-1.0715, -1.427e-01, -1.0244e-01, 1.3608e-01, -6.0891e-02, 1.4336e-02, -1.8569e-03, 1.1705e-04, -1.5141e-06, -1.1905e-07),
    13: (-5.6567, -1.4114e-01, 5.0049e-02, -7.0481e-03, -3.1733e-04, 1.1262e-04, 3.7663e-05, -1.333e-05, 1.4758e-06, -5.755e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-8")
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
