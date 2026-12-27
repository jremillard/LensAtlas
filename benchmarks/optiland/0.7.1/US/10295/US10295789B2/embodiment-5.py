"""US10295789B2/embodiment-5: miniature camera lens, 4 elements, 5.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.2 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.239, None),  # 1
    (INF, -0.239, None),  # 2: stop
    (1.355, 1.006, (1.535, 55.6)),
    (-33.748, 0.028, None),
    (15.261, 0.21, (1.65, 21.4)),  # 5
    (2.241, 0.907, None),
    (-2.739, 0.317, (1.65, 21.4)),
    (-1.575, 0.066, None),
    (-1.789, 0.202, (1.535, 55.6)),
    (-79.955, 1.39, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-3.4047, 1.3735e-01, -2.0241e-02, -1.661e-01, 3.025e-01, -2.7985e-01, 8.5099e-02),
    4: (-487.0, -1.472e-01, 1.5679e-01, -6.2354e-01, 1.2021e+00, -1.0636e+00, 3.4563e-01),
    5: (339.64, 8.2486e-02, 1.1414e-01, -5.9089e-01, 6.2842e-01, 5.6798e-01, -9.2329e-01),
    6: (6.9361, 2.1675e-01, -2.3891e-01, 1.6923e+00, -6.7964e+00, 1.2967e+01, -8.9346e+00),
    7: (2.2952, -7.2221e-02, 4.1182e-01, -3.4012e+00, 8.9911e+00, -1.0882e+01, 4.9579e+00),
    8: (0.69875, 1.3081e-01, 6.4333e-01, -4.8961e+00, 1.1011e+01, -1.0332e+01, 3.4883e+00),
    9: (0.30992, 7.2698e-03, 2.1316e-01, -3.0463e+00, 7.7299e+00, -7.3565e+00, 2.3864e+00),
    10: (449.32, -1.9221e-01, -3.4085e-02, 2.74e-01, -3.2619e-01, 1.6734e-01, -3.6132e-02),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295789B2/embodiment-5")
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
