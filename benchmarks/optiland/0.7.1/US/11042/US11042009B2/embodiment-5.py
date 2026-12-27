"""US11042009B2/embodiment-5: miniature camera lens, 6 elements, 3.67 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.882, 0.492, (1.535, 56.3)),
    (-6.612, 0.052, None),
    (6.962, 0.22, (1.614, 25.6)),
    (2.018, 0.576, None),  # 5
    (31.947, 0.278, (1.535, 56.3)),
    (-3.207, 0.174, None),
    (-1.119, 0.521, (1.535, 56.3)),
    (-1.391, 0.068, None),
    (-9.701, 0.3, (1.535, 56.3)),  # 10
    (-312.5, 0.098, None),
    (1.437, 0.789, (1.535, 56.3)),
    (1.195, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.539, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.73824, -2.9869e-02, -5.1558e-03, -1.0234e-01, 9.3468e-02, -3.8137e-02, -1.5258e-01, 0.0),
    3: (-1.0, -1.8948e-02, -1.34e-03, -4.1954e-02, -2.1518e-01, 1.3033e-01, -2.6303e-02, 0.0),
    4: (-1.0, -1.1516e-01, 1.5103e-01, -3.7101e-02, -3.49e-01, 2.2739e-01, 6.8536e-02, -3.3612e-02),
    5: (-5.6154, -3.8675e-02, 8.3619e-02, 4.9392e-02, -2.6627e-01, 1.9755e-01, -4.4335e-02, 0.0),
    6: (-1.0, -7.5992e-02, -1.5095e-01, 3.1091e-01, -6.3246e-01, 4.9802e-01, -1.0436e-01, 0.0),
    7: (1.0, 3.3774e-02, -1.1879e-01, 2.0304e-01, -3.1808e-01, 2.2008e-01, -5.5818e-02, 6.9569e-03),
    8: (-4.7279, -4.8791e-02, 1.1697e-01, -3.9901e-02, 5.4138e-03, -8.4307e-04, 2.7953e-04, -9.1173e-04),
    9: (-1.3153, -3.802e-02, 1.0799e-01, -1.5032e-01, 1.3238e-01, -5.7622e-02, 1.2026e-02, 0.0),
    10: (-20.0, -1.0999e-02, -1.5761e-02, 7.8413e-03, -1.9677e-03, 4.3471e-04, -1.259e-04, 3.8207e-06),
    11: (1.8346, -4.9626e-03, -1.7298e-02, 1.0048e-02, -2.8627e-03, 5.779e-04, -7.8221e-05, 1.6611e-08),
    12: (-6.1839, -5.1118e-02, -1.5288e-02, 1.1871e-02, -2.528e-03, 2.4092e-04, -9.0655e-06, 1.4484e-07),
    13: (-3.7977, -4.9537e-02, 7.7175e-03, -6.2528e-04, -9.4533e-05, 2.8745e-05, -3.1333e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11042009B2/embodiment-5")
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
