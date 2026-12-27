"""US9897782B1/embodiment-1: wide-angle lens, 6 elements, 1.924 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 6
EPD = 1.924 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (3.602, 0.997, (1.535, 56)),
    (1.128, 1.487, None),
    (8.536, 0.948, (1.635, 23.9)),
    (-18.448, 0.569, None),  # 5
    (INF, -0.051, None),  # 6: stop
    (2.284, 0.752, (1.535, 56)),
    (-1.887, 0.067, None),
    (-10.374, 0.499, (1.635, 23.9)),
    (1.749, 0.102, None),  # 10
    (3.059, 1.181, (1.535, 56)),
    (-1.647, 0.267, None),
    (6.994, 0.83, (1.635, 23.9)),
    (1.722, 0.837, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.8183, 2.2103e-03, 2.0892e-04, -9.9356e-06, -2.3417e-07),
    3: (-0.78124, 8.7666e-03, 3.7065e-03, 1.0233e-03, -2.0247e-04),
    4: (-29.968, -2.735e-02, -1.4394e-02, 7.1462e-03, -9.428e-04),
    5: (76.186, -5.1268e-02, 1.2007e-02, 7.4042e-04, -2.3212e-04),
    7: (-4.4309, -5.8063e-03, -3.0707e-02, 5.7394e-03, -1.1363e-01),
    8: (1.8221, 9.0986e-02, -1.2216e-01, 3.7606e-02, -2.1594e-02),
    9: (30.544, -9.2739e-02, 8.3309e-02, -1.6525e-01, 1.0811e-01),
    10: (-9.4289, 2.129e-02, 2.6802e-03, 1.9547e-03, 4.5367e-05),
    11: (-1.7273, -7.7675e-03, 1.2635e-02, -2.0405e-03, 4.6954e-04),
    12: (-2.7736, 1.7242e-02, 3.0183e-03, -8.1547e-03, 3.6294e-03),
    13: (-187.17, -4.6913e-02, -1.3864e-02, 2.4192e-03, -2.1398e-03),
    14: (-9.1363, -3.9966e-02, 3.8393e-03, -1.0338e-03, 8.5276e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9897782B1/embodiment-1")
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
