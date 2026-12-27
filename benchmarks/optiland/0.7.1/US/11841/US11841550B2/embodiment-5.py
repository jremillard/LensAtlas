"""US11841550B2/embodiment-5: miniature camera lens, 6 elements, 3.81 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.178, None),  # 1: stop
    (-2.195, 0.768, (1.669, 19.5)),
    (-2.645, 0.05, None),
    (-9.976, 0.729, (1.544, 56)),
    (-2.419, 0.03, None),  # 5
    (INF, 3.0, (1.517, 64.2)),
    (INF, 0.03, None),
    (67.012, 0.244, (1.669, 19.5)),
    (3.295, 0.361, None),
    (-57.603, 0.9, (1.544, 56)),  # 10
    (-2.063, 0.03, None),
    (INF, 0.0, None),
    (12.608, 0.717, (1.544, 56)),
    (48.536, 0.18, None),
    (1.21, 0.427, (1.544, 56)),  # 15
    (0.959, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.606, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.8417, 2.3046e-02, -3.8123e-02, 4.1033e-02, -6.9358e-03, -1.6581e-02, 1.0551e-02),
    3: (-2.994, 1.5168e-02, 9.9309e-03, -2.9451e-02, 1.5441e-02, 3.629e-03, 7.9155e-04),
    4: (-1.0, -4.8609e-02, -4.0187e-02, 1.0468e-02, -1.7198e-03, -8.9735e-03, 5.8027e-03),
    5: (2.0894, -2.3181e-02, 6.8862e-03, -2.9763e-03, 9.1458e-04, -6.6795e-04, 4.28e-04),
    8: (-1.0, 8.0466e-03, 2.6999e-03, -3.1899e-05, -1.3774e-04, -2.2578e-05, 8.0769e-06),
    9: (-0.15607, 4.0356e-04, 8.1277e-04, 5.9546e-05, -2.8591e-05, -1.0128e-05, -7.2104e-07),
    10: (-100.0, 1.1626e-02, 1.1193e-03, 3.9365e-04, 1.1491e-04, 7.6877e-06, -7.0171e-06),
    11: (-1.3803, 6.3216e-03, 2.3899e-03, 2.9378e-04, 1.0774e-04, 1.8067e-05, -5.609e-07),
    13: (18.824, 1.2396e-02, 9.4988e-04, -1.0408e-04, -3.8528e-05, -1.5371e-06, 2.3858e-06),
    14: (-624.91, 5.8973e-03, -2.5667e-03, 6.9079e-05, 1.6383e-05, 1.9176e-06, 1.1626e-06),
    15: (-2.5749, 2.9643e-02, -1.9516e-02, -6.1789e-04, 2.8858e-04, 2.1098e-05, -5.1303e-06),
    16: (-2.3811, 4.632e-02, -4.0861e-02, 6.4201e-03, -2.57e-04, -8.1077e-07, -1.1274e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-5")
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
