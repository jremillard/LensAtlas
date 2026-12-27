"""US9709776B2/embodiment-1: miniature camera lens, 6 elements, 6.2 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.2 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.556, None),  # 1: stop
    (1.564, 0.93, (1.544, 56)),
    (31.758, 0.186, None),
    (-44.351, 0.25, (1.639, 23.5)),
    (3.205, 0.527, None),  # 5
    (9.663, 0.338, (1.544, 56)),
    (9.65, 0.331, None),
    (-18.268, 0.396, (1.639, 23.5)),
    (-10.977, 0.876, None),
    (-10.622, 0.331, (1.544, 56)),  # 10
    (3.341, 0.127, None),
    (22.127, 0.884, (1.639, 23.5)),
    (-20.47, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.216, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10422, 5.9279e-03, -3.8975e-03, 1.4508e-02, -1.1007e-02, 5.2654e-03, 0.0, 0.0),
    3: (63.26, -2.7661e-02, -9.6731e-03, 2.0694e-01, -3.3157e-01, 2.3573e-01, -6.7427e-02, 0.0),
    4: (-73.778, -1.0725e-01, 1.9351e-01, 1.2238e-01, -5.4985e-01, 4.9928e-01, -1.6523e-01, 0.0),
    5: (-1.1468, -4.4849e-02, 2.7318e-01, -7.4407e-02, -1.2947e-01, 9.0637e-02, 0.0, 0.0),
    6: (33.839, -7.8106e-03, 6.473e-02, 1.29e-01, -2.3188e-01, 1.5174e-01, -4.1142e-02, 0.0),
    7: (63.338, 3.8423e-03, 6.0197e-02, 6.8136e-02, -1.1957e-01, 8.6201e-02, -3.0009e-02, 0.0),
    8: (39.095, -1.2216e-02, 4.2458e-03, 9.3324e-05, 1.3554e-04, 0.0, 0.0, 0.0),
    9: (34.521, -2.6235e-03, -1.0102e-03, 5.0678e-04, -2.2581e-06, 0.0, 0.0, 0.0),
    10: (37.259, -1.365e-01, -3.1139e-02, 8.0188e-02, -3.5736e-02, 3.1094e-03, 1.658e-03, -3.1116e-04),
    11: (0.1117, -1.792e-01, 4.1315e-02, 3.1426e-02, -2.7518e-02, 8.8466e-03, -1.377e-03, 8.6696e-05),
    12: (-90.0, -8.3888e-02, 9.4433e-02, -4.84e-02, 1.3883e-02, -2.3698e-03, 2.2308e-04, -8.8134e-06),
    13: (73.132, -8.3507e-02, 7.6778e-02, -3.3033e-02, 8.0335e-03, -1.1644e-03, 9.3121e-05, -3.0641e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9709776B2/embodiment-1")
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
