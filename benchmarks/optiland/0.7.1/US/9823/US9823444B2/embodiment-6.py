"""US9823444B2/embodiment-6: miniature camera lens, 5 elements, 1.275 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.275 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.69976, 2.172658, (1.617998, 63.3959)),  # 1
    (9.12535, 1.948887, None),
    (7.78438, 1.451653, (1.565, 58)),
    (1.92127, 6.789355, None),
    (3.25516, 1.461703, (1.565, 58)),  # 5
    (-16.6761, 0.975439, None),
    (INF, 0.057715, None),  # 7: stop
    (10.18345, 1.438462, (1.565, 58)),
    (-1.6116, 0.05, None),
    (-211.233, 0.527661, (1.65, 21.4)),  # 10
    (2.65676, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.999897, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.491219, 9.7471e-05, -7.67931e-06, -1.56151e-07, -5.05246e-09, 2.56374e-10, -2.71912e-12),
    4: (-0.806365, 6.69612e-04, 2.04302e-05, -8.99108e-06, -6.94272e-07, -3.32342e-08, 4.45177e-10),
    5: (-0.515402, -2.76164e-03, 6.35616e-04, -1.28165e-04, 5.39798e-05, -1.68483e-08, 1.04032e-15),
    6: (-4.073799, 7.95025e-03, 1.06075e-03, -8.02259e-05, 1.52985e-04, 2.49661e-08, 2.38721e-15),
    7: (24.275531, -7.31035e-03, -5.57048e-03, 4.16565e-03, -1.41599e-02, 2.4989e-08, 4.36061e-09),
    8: (-5.226879, -6.03147e-02, -3.29659e-02, 2.93955e-02, -1.10122e-02, 8.37106e-09, -1.04306e-09),
    9: (0.0, -4.75465e-02, -5.67368e-02, 2.96813e-02, -9.37602e-03, -1.77469e-09, -4.28806e-10),
    10: (-10.492506, -1.89985e-02, -3.59276e-03, 2.00042e-03, -2.55987e-04, -7.24727e-08, -9.16929e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823444B2/embodiment-6")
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
