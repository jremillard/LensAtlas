"""US9557535B1/embodiment-6: miniature camera lens, 5 elements, 2.57 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.57 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.754, 0.203, (1.544, 55.9)),  # 1
    (-4.116, 0.103, None),
    (INF, -0.073, None),  # 3: stop
    (2.487, 0.316, (1.544, 55.9)),
    (5.247, 0.324, None),  # 5
    (-15.838, 0.293, (1.65, 21.4)),
    (3.241, 0.092, None),
    (15.811, 0.981, (1.544, 55.9)),
    (-0.743, 0.217, None),
    (33.228, 0.4, (1.53, 55.8)),  # 10
    (0.772, 0.5, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-74.18, -1.6911e-01, 3.3828e-01, 1.9543e-01, -1.4282e+00, 2.1459e+00, -1.147e+00, 0.0),
    2: (14.754, 1.3703e-01, 4.6707e-01, -1.1356e+00, 1.6763e+00, -8.689e-01, 6.7149e-02, 0.0),
    4: (-18.938, 3.4648e-01, 1.2228e-01, -1.5501e+00, 3.054e+00, -2.604e+00, 0.0, 0.0),
    5: (2.7771, -3.0105e-01, 2.3386e-01, -9.8035e-01, 1.4422e+00, -1.2042e+00, 0.0, 0.0),
    6: (-90.0, -6.653e-01, 5.5769e-01, -1.9185e+00, 2.9846e+00, -9.7097e-01, 0.0, 0.0),
    7: (-90.0, -1.9033e-01, -1.6227e-01, 7.1776e-01, -7.6197e-01, 3.7421e-01, 0.0, 0.0),
    8: (22.084, -9.656e-02, 2.7021e-01, -7.5795e-01, 1.8986e+00, -2.5723e+00, 1.7213e+00, -4.5567e-01),
    9: (-4.1069, -3.9081e-01, 6.3157e-01, -8.2421e-01, 7.5015e-01, -3.2047e-01, 4.9706e-02, 0.0),
    10: (-34.004, -2.0263e-01, -1.1584e-01, 3.5911e-01, -3.3532e-01, 1.6196e-01, -3.9016e-02, 3.6876e-03),
    11: (-4.6426, -1.8063e-01, 1.1675e-01, -5.3678e-02, 1.4444e-02, -2.1685e-03, 1.4289e-04, 1.8193e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557535B1/embodiment-6")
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
