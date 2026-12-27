"""US11899172B2/embodiment-2: miniature camera lens, 5 elements, 3.57 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 3
EPD = 3.57 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.588, 0.3, (1.65, 18.4)),  # 1
    (-2.9, 0.504, None),
    (INF, -0.474, None),  # 3: stop
    (1.845, 0.734, (1.65, 18.4)),
    (1.98, 0.334, None),  # 5
    (INF, 0.263, None),
    (4.928, 0.868, (1.7, 29.2)),
    (-5.638, 0.948, None),
    (-1.569, 0.4, (1.65, 18.4)),
    (-1.371, 0.118, None),  # 10
    (3.391, 0.744, (1.65, 18.4)),
    (1.732, 0.7, None),
    (INF, 0.11, (1.508, 64.2)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.2471, 1.3691e-01, -9.7702e-02, 6.2251e-02, -2.3718e-02, 5.2191e-03, -5.9319e-04, 2.5468e-05, 0.0, 0.0),
    2: (-0.82171, 7.946e-02, 2.4789e-02, -1.1887e-01, 1.7354e-01, -1.3841e-01, 6.7552e-02, -2.0171e-02, 3.4016e-03, -2.4852e-04),
    4: (-1.6427, -6.7591e-02, 7.8965e-02, -7.605e-02, 5.2628e-02, -2.2919e-02, 5.5392e-03, -5.751e-04, 7.261e-07, 0.0),
    5: (-8.6623, 3.4244e-02, -5.5644e-02, 4.3159e-02, -2.4652e-02, 8.626e-03, -1.6769e-03, 1.3168e-04, 0.0, 0.0),
    7: (0.0, -1.9531e-02, 1.6006e-03, -7.999e-03, 1.4719e-03, 3.629e-04, -3.6327e-04, 7.4482e-05, 1.1141e-06, 0.0),
    8: (1.5117, -6.7892e-03, -1.9515e-02, 1.5772e-02, -1.1611e-02, 5.1362e-03, -1.2136e-03, 1.1935e-04, 0.0, 0.0),
    9: (-2.3326, -4.4642e-02, 8.0237e-02, -1.5838e-01, 1.7578e-01, -8.9066e-02, 1.7328e-02, 1.6962e-03, -1.1934e-03, 1.3219e-04),
    10: (-1.159, 1.3452e-02, 7.0582e-02, -1.2842e-01, 1.2463e-01, -6.0157e-02, 1.5691e-02, -2.2393e-03, 1.5525e-04, -2.9397e-06),
    11: (0.1438, -1.2449e-01, 9.386e-02, -7.8661e-02, 4.7737e-02, -1.9347e-02, 5.1077e-03, -8.3967e-04, 7.7779e-05, -3.0914e-06),
    12: (-0.74149, -1.8477e-01, 1.145e-01, -6.3694e-02, 2.5349e-02, -6.9154e-03, 1.2487e-03, -1.4191e-04, 9.1484e-06, -2.5374e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11899172B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
