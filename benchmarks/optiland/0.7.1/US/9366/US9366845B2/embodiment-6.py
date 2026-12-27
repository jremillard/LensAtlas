"""US9366845B2/embodiment-6: miniature camera lens, 7 elements, 5.04 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.04 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.496, 0.704, (1.544, 55.9)),  # 1
    (15.83, 0.04, None),
    (INF, 0.265, None),  # 3: stop
    (12.102, 0.38, (1.64, 23.3)),
    (3.258, 0.217, None),  # 5
    (3.681, 0.257, (1.64, 23.3)),
    (3.444, 0.1, None),
    (4.115, 0.803, (1.544, 55.9)),
    (-11.231, 0.159, None),
    (-2.897, 0.435, (1.64, 23.3)),  # 10
    (-4.675, 0.291, None),
    (2.869, 0.678, (1.544, 55.9)),
    (23.81, 0.828, None),
    (-81.301, 0.33, (1.544, 55.9)),
    (2.432, 0.45, None),  # 15
    (INF, 0.405, (1.517, 64.2)),
    (INF, 0.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.068595, -2.8321e-03, -1.4731e-03, 5.1463e-03, -4.5969e-03, 1.855e-03, -2.9802e-04, 0.0),
    2: (40.0, -4.0467e-02, 6.146e-02, -5.6709e-02, 2.7905e-02, -6.1855e-03, 3.2919e-04, 0.0),
    4: (-50.0, -7.7538e-02, 8.9954e-02, -6.3382e-02, 2.6509e-02, -5.6856e-03, 4.3958e-04, 0.0),
    5: (-44.437, 3.3929e-02, -4.8589e-02, 5.8078e-02, -3.8458e-02, 1.2547e-02, -1.5466e-03, 0.0),
    6: (-41.338, 2.3159e-03, -9.2979e-03, 1.3899e-03, -3.6916e-03, 8.882e-04, -5.8326e-05, 0.0),
    7: (-51.797, -3.2142e-03, -4.5231e-03, -2.3837e-03, -5.8788e-04, 3.6482e-04, 0.0, 0.0),
    8: (-90.0, -1.0487e-02, -7.4209e-03, -1.1805e-03, 5.1669e-04, 1.6909e-04, 0.0, 0.0),
    9: (36.727, -5.695e-02, 2.7187e-02, -1.3948e-02, -8.1876e-03, 1.1294e-02, -4.1351e-03, 5.0449e-04),
    10: (0.86207, -2.0581e-02, 5.3934e-02, -5.162e-02, 2.6968e-02, -6.3214e-03, 4.8172e-04, 0.0),
    11: (-4.5958, -6.5935e-02, 5.9828e-02, -3.6983e-02, 1.4619e-02, -2.9677e-03, 2.3684e-04, 0.0),
    12: (-17.235, -4.6214e-03, 6.7552e-03, -9.7961e-03, 3.4642e-03, -6.8309e-04, 5.6245e-05, 0.0),
    13: (5.1086, 1.7428e-03, 1.8709e-03, -3.3402e-03, 7.5757e-04, -6.2829e-05, 1.6766e-06, 0.0),
    14: (-90.0, -1.4438e-01, 4.2329e-02, -7.1465e-03, 9.1033e-04, -8.3643e-05, 4.6641e-06, -1.1633e-07),
    15: (-3.7825, -1.0384e-01, 3.6797e-02, -9.2589e-03, 1.5265e-03, -1.5384e-04, 8.3954e-06, -1.8664e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-6")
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
