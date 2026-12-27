"""US10656382B2/embodiment-2: wide-angle lens, 5 elements, 1.46 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.46 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.759, 0.896, (1.544, 56)),  # 1
    (1.847, 0.419, None),
    (INF, 0.035, None),  # 3: stop
    (2.625, 0.738, (1.544, 56)),
    (-0.982, 0.03, None),  # 5
    (3.176, 0.25, (1.66, 20.4)),
    (1.459, 0.167, None),
    (-5.714, 0.8, (1.544, 56)),
    (-0.881, 0.035, None),
    (1.03, 0.32, (1.66, 20.4)),  # 10
    (0.596, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-29.334, 1.4099e-01, -7.2155e-02, 3.1438e-02, -7.4187e-03, 5.6619e-04, 0.0, 0.0),
    2: (-20.93, 9.2215e-01, -6.4899e-01, 1.22e+00, 1.6144e+00, 0.0, 0.0, 0.0),
    4: (-3.348, 3.2594e-02, -1.2951e-01, 3.3507e-02, -2.0409e+00, 0.0, 0.0, 0.0),
    5: (-1.5934, -1.8603e-01, 4.4494e-01, -1.9114e+00, 3.3163e+00, -3.7057e+00, 0.0, 0.0),
    6: (-85.556, -2.5976e-01, 1.3052e-01, -9.4941e-02, -1.6961e-02, -2.3713e-01, 0.0, 0.0),
    7: (-6.8696, -2.5246e-01, 3.6467e-01, -3.2032e-01, 2.0884e-01, -4.2467e-02, 0.0, 0.0),
    8: (-89.574, 2.5335e-01, -5.7296e-01, 1.0938e+00, -1.1109e+00, 6.1183e-01, -1.4104e-01, 0.0),
    9: (-1.0581, -3.0011e-01, 2.0066e+00, -5.4267e+00, 8.3773e+00, -7.3425e+00, 3.4194e+00, -6.4937e-01),
    10: (-9.524, -5.6466e-01, 4.7747e-01, -6.3737e-01, 6.5367e-01, -5.3248e-01, 2.3629e-01, -3.7447e-02),
    11: (-3.5854, -5.0933e-01, 5.9459e-01, -5.1218e-01, 2.8429e-01, -9.7106e-02, 1.8027e-02, -1.3708e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656382B2/embodiment-2")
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
