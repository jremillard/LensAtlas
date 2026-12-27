"""US11668907B2/embodiment-4: miniature camera lens, 6 elements, 7.69 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.69 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.755, None),  # 1: stop
    (1.846, 1.101, (1.545, 56.1)),
    (29.085, 0.03, None),
    (6.101, 0.373, (1.679, 18.4)),
    (3.351, 0.787, None),  # 5
    (9.955, 0.286, (1.534, 55.9)),
    (5.666, 0.16, None),
    (INF, 0.369, None),
    (-7.528, 0.225, (1.544, 56)),
    (4.835, 1.25, None),  # 10
    (-3.23, 0.614, (1.669, 19.5)),
    (-1.82, 0.032, None),
    (-1.777, 0.393, (1.566, 37.4)),
    (-4.238, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.107, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.4233, 8.4858e-03, -1.467e-02, 1.5607e-02, -7.2287e-03, 1.2187e-03, 0.0, 0.0, 0.0, 0.0),
    3: (71.483, -2.8717e-01, 6.9876e-01, -8.3028e-01, 5.5433e-01, -2.1261e-01, 4.4014e-02, -3.8209e-03, 0.0, 0.0),
    4: (4.7525, -2.3813e-01, 6.4039e-01, -6.7832e-01, 3.1778e-01, -2.7963e-02, -2.5509e-02, 6.2951e-03, 0.0, 0.0),
    5: (0.13551, 3.0928e-02, 1.4587e-01, -8.8678e-02, -9.5263e-02, 1.425e-01, -4.68e-02, 0.0, 0.0, 0.0),
    6: (90.0, 1.8192e-01, -4.2384e-01, 1.8942e+00, -5e+00, 7.1071e+00, -5.1706e+00, 1.4658e+00, 0.0, 0.0),
    7: (39.022, 4.7818e-02, -1.2589e-01, 3.1752e-01, -1.284e+00, 1.7327e+00, -9.9127e-01, 0.0, 0.0, 0.0),
    9: (-6.0288, -1.2536e-01, -2.8239e+00, 2.2577e+01, -1.0408e+02, 2.8589e+02, -4.6547e+02, 4.1317e+02, -1.5384e+02, 0.0),
    10: (-79.843, -8.9054e-02, -1.4091e-01, 1.1449e+00, -3.4202e+00, 5.4125e+00, -3.7229e+00, -7.8386e-01, 2.7246e+00, -1.1645e+00),
    11: (1.9596, -7.8402e-02, 2.6818e-01, -6.3976e-01, 9.6131e-01, -9.4713e-01, 6.2085e-01, -2.6409e-01, 6.5441e-02, -7.0305e-03),
    12: (0.0069394, -2.7226e-02, 1.6568e-02, 1.9317e-02, -1.8716e-02, 7.4496e-03, -2.1775e-03, 3.8685e-04, 0.0, 0.0),
    13: (-0.15144, 6.5463e-02, -3.5594e-01, 7.1166e-01, -6.8123e-01, 3.7863e-01, -1.2707e-01, 2.5349e-02, -2.7615e-03, 1.264e-04),
    14: (1.7775, -9.3243e-02, -6.2992e-02, 2.1107e-01, -1.9304e-01, 9.4699e-02, -2.7318e-02, 4.5536e-03, -3.8903e-04, 1.1698e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-4")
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
