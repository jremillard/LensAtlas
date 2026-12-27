"""US10241305B2/embodiment-4: miniature camera lens, 6 elements, 3.86 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.505, None),  # 1: stop
    (1.605, 0.632, (1.545, 56.1)),
    (4.093, 0.198, None),
    (2.688, 0.23, (1.66, 20.4)),
    (1.97, 0.216, None),  # 5
    (INF, 0.064, None),
    (6.974, 0.503, (1.544, 56)),
    (-3.043, 0.059, None),
    (-2.783, 0.338, (1.66, 20.4)),
    (-11.006, 0.341, None),  # 10
    (7.67, 0.572, (1.66, 20.4)),
    (-2.493, 0.189, None),
    (40.143, 0.341, (1.614, 26)),
    (1.238, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.67895, -2.1378e-02, -5.7378e-03, 4.8694e-03, -2.1391e-02, 1.7658e-02, -6.8207e-03, 0.0),
    3: (-13.146, -7.2919e-02, 7.9642e-02, -4.1806e-02, 3.2104e-02, -2.8353e-02, 1.4325e-02, 0.0),
    4: (-47.582, -2.8453e-02, -4.7894e-01, 1.3007e+00, -1.5856e+00, 9.8796e-01, -2.5707e-01, 0.0),
    5: (-17.389, 1.3618e-02, -3.4709e-01, 9.2689e-01, -1.0255e+00, 5.672e-01, -1.1929e-01, 0.0),
    7: (36.176, -4.4057e-02, -1.0316e-01, -3.4967e-02, 1.9386e-01, -2.2649e-01, 9.4615e-02, 0.0),
    8: (-2.8913, 2.1496e-01, -8.6632e-01, 1.3123e+00, -9.7684e-01, 3.1436e-01, -2.7511e-02, 0.0),
    9: (0.93188, 1.7773e-01, -7.7738e-01, 1.4347e+00, -1.0595e+00, 2.0562e-01, 1.2297e-01, -5.1565e-02),
    10: (-82.917, -6.5354e-02, -2.7266e-01, 6.954e-01, -7.4522e-01, 4.5566e-01, -1.5008e-01, 2.0155e-02),
    11: (1.3501, 6.0591e-02, -2.6699e-01, 1.6944e-01, -1.8324e-02, -3.8167e-02, 1.8586e-02, -2.4027e-03),
    12: (-18.092, 1.9586e-01, -4.0736e-01, 2.8574e-01, -1.1443e-01, 3.0077e-02, -4.8323e-03, 3.4705e-04),
    13: (-90.0, -2.3747e-01, -3.9418e-02, 8.014e-02, -1.542e-02, -3.3595e-03, 1.3791e-03, -1.2142e-04),
    14: (-7.7283, -1.9117e-01, 1.0814e-01, -3.9011e-02, 9.0588e-03, -1.3704e-03, 1.2032e-04, -4.4143e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-4")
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
