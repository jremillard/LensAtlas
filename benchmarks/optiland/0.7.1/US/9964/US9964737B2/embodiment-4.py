"""US9964737B2/embodiment-4: miniature camera lens, 6 elements, 3.953 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.953 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.011, None),  # 1: stop
    (3.874273002, 0.578, (1.544, 55.96)),
    (62.55736428, 0.0, None),
    (INF, 0.18, None),
    (7.075906865, 0.3, (1.642, 22.46)),  # 5
    (3.226004031, 0.239, None),
    (4.603635743, 0.637, (1.544, 55.96)),
    (-11.05896415, 0.422, None),
    (-1.67306319, 0.9, (1.544, 55.96)),
    (-0.99456257, 0.05, None),  # 10
    (8.50550655, 0.38, (1.642, 22.46)),
    (-3.446458513, 0.05, None),
    (288.1612039, 0.4, (1.642, 22.46)),
    (1.084819191, 0.648, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-19.75031, 6.566516e-02, -2.160242e-01, 5.787925e-01, -9.467813e-01, 7.269769e-01, -5.113311e-02, -2.644827e-01, 1.112092e-01),
    3: (-90.0, -6.541466e-02, 1.044811e-01, -3.290994e-01, 4.798303e-01, -4.594323e-01, 2.458585e-01, -5.674044e-02, 0.0),
    5: (-58.2775, -1.108596e-01, 1.805143e-01, -4.654192e-01, 6.683454e-01, -6.279983e-01, 3.14226e-01, -6.339533e-02, 0.0),
    6: (-22.31523, -5.345374e-02, 7.380626e-02, -1.18823e-01, 1.005382e-01, -6.155161e-02, 2.248675e-02, -3.369276e-03, 0.0),
    7: (-39.99062, -3.858182e-02, 1.558833e-02, -5.990319e-02, 7.753432e-02, -5.984151e-02, 2.320012e-02, -3.305778e-03, 0.0),
    8: (-68.68028, -6.496371e-02, 1.655399e-02, -1.538121e-02, -7.532199e-03, 1.853751e-02, -9.033276e-03, 1.414097e-03, 0.0),
    9: (-2.232173, -1.016826e-01, 1.404297e-01, -1.898174e-01, 1.674289e-01, -7.386623e-02, 1.540271e-02, -1.210635e-03, 0.0),
    10: (-1.992574, -6.00393e-02, 7.282356e-02, -8.593294e-02, 5.740882e-02, -1.908186e-02, 3.047681e-03, -1.832913e-04, 0.0),
    11: (-13.33945, -9.994773e-02, 8.801968e-02, -3.645659e-02, 8.563675e-03, -1.428716e-03, 1.70258e-04, -1.001851e-05, 0.0),
    12: (-90.0, -2.724956e-02, 6.341556e-02, -3.078908e-02, 7.199098e-03, -9.197079e-04, 6.20095e-05, -1.735507e-06, 0.0),
    13: (-89.99932, 1.053005e-01, -5.858546e-02, 1.56283e-02, -2.290731e-03, 1.790568e-04, -6.437461e-06, 6.299563e-08, 0.0),
    14: (-5.556987, 6.03999e-03, -1.11617e-02, 3.422519e-03, -5.953725e-04, 6.346665e-05, -3.905286e-06, 1.042365e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9964737B2/embodiment-4")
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
