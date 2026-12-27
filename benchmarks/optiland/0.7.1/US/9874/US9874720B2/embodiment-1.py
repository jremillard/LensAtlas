"""US9874720B2/embodiment-1: miniature camera lens, 5 elements, 4.26 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.393, None),  # 1: stop
    (1.434, 0.629, (1.535, 55.7)),
    (11.535, 0.052, None),
    (16.839, 0.23, (1.65, 21.4)),
    (3.549, 0.379, None),  # 5
    (-22.317, 0.407, (1.614, 25.6)),
    (-37.683, 0.459, None),
    (3.714, 0.344, (1.583, 30.2)),
    (3.756, 0.403, None),
    (2.71, 0.821, (1.53, 55.8)),  # 10
    (1.798, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9057, 1.48e-01, 3.1631e-02, -2.1381e-01, 3.0089e-01, -1.4879e-01, -5.6929e-05, -6.3564e-05),
    3: (81.126, -2.01e-01, 4.007e-01, -3.2339e-01, 6.1536e-02, -1.1828e-03, 1.432e-03, -3.9417e-04),
    4: (-67.7, -2.5701e-01, 7.1822e-01, -8.1482e-01, 5.9678e-01, -4.0758e-01, 2.5424e-01, -6.9494e-02),
    5: (-27.476, -3.7903e-02, 4.4152e-01, -1.1901e+00, 3.2337e+00, -5.609e+00, 5.1544e+00, -1.8174e+00),
    6: (84.244, -1.7204e-01, 3.0087e-02, -5.1244e-02, 4.0113e-01, -9.7297e-01, 1.074e+00, -4.0524e-01),
    7: (-90.0, -1.4988e-01, -3.482e-03, 1.3167e-01, -1.9575e-01, 1.8094e-01, -7.5692e-02, 1.8109e-02),
    8: (-73.247, 4.5048e-02, -2.2075e-01, 2.5995e-01, -2.68e-01, 1.7767e-01, -6.6427e-02, 1.0581e-02),
    9: (-71.121, -2.7074e-02, -8.4917e-03, -1.9701e-02, 1.8416e-02, -6.4598e-03, 1.1475e-03, -9.7581e-05),
    10: (-19.266, -1.5012e-01, 3.2235e-02, 5.6233e-03, -2.806e-03, 2.9319e-04, 5.1258e-06, -1.7248e-06),
    11: (-6.5499, -8.1795e-02, 2.9107e-02, -1.1326e-02, 3.3138e-03, -6.1702e-04, 6.2622e-05, -2.5742e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-1")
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
