"""US9235032B1/embodiment-3: miniature camera lens, 6 elements, 4.11 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.777, 0.632, (1.544, 55.9)),
    (95.236, 0.086, None),
    (17.416, 0.26, (1.64, 23.3)),
    (2.979, 0.362, None),  # 5
    (32.941, 0.6, (1.53, 55.8)),
    (-6.525, 0.445, None),
    (-2.488, 0.461, (1.53, 55.8)),
    (-1.229, 0.05, None),
    (10.424, 0.26, (1.64, 23.3)),  # 10
    (4.517, 0.456, None),
    (-66.667, 0.586, (1.53, 55.8)),
    (1.861, 0.451, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.153, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.5794, 8.3114e-02, -2.5602e-02, 1.7479e-02, -1.0121e-02, 6.2431e-03, -9.9095e-03, 0.0, 0.0),
    3: (3.0, -4.7558e-02, 1.1163e-01, -1.3351e-01, 3.1473e-02, -4.0495e-04, 0.0, 0.0, 0.0),
    4: (-10.0, -8.5598e-02, 2.7002e-01, -5.1549e-01, 7.3817e-01, -8.0575e-01, 4.9981e-01, -1.2e-01, 0.0),
    5: (-15.0, 2.0672e-02, 1.3722e-01, -1.9397e-01, 1.2654e-01, 2.0423e-02, -8.1745e-02, 4.12e-02, 0.0),
    6: (-10.0, -9.0666e-02, -9.9574e-03, -3.6866e-02, 2.3662e-02, -3.6394e-02, 7.7076e-03, 0.0, 0.0),
    7: (-5.7208, -8.4972e-02, -1.2064e-02, -1.3486e-02, 1.2708e-03, -1.7567e-04, 0.0, 0.0, 0.0),
    8: (1.5652, -3.1942e-02, 7.6629e-03, 3.0254e-02, -6.4867e-03, -4.6604e-04, -2.2411e-05, 0.0, 0.0),
    9: (-0.68371, 9.6966e-02, -8.6073e-02, 8.7104e-02, -2.7431e-02, 2.442e-03, 5.2005e-06, 0.0, 0.0),
    10: (0.0041665, -2.0024e-02, -1.2855e-03, -3.7156e-03, 2.8539e-04, -1.1246e-04, 5.3241e-05, 0.0, 0.0),
    11: (-100.0, 4.4025e-03, -1.3828e-02, 9.52e-04, 9.2446e-05, 1.7164e-05, -1.5221e-06, 0.0, 0.0),
    12: (-10.0, -1.2262e-01, 7.0584e-02, -3.9166e-02, 1.4056e-02, -2.7121e-03, 2.5635e-04, -1.0805e-05, 1.0359e-07),
    13: (-5.608, -7.771e-02, 4.2199e-02, -1.9181e-02, 5.9731e-03, -1.2198e-03, 1.5391e-04, -1.0798e-05, 3.1868e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-3")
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
