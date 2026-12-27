"""US10241298B1/embodiment-3: miniature camera lens, 7 elements, 3.877 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.877 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.08, None),  # 1: stop
    (-25.203, 0.22, (1.6613, 20.37)),
    (13.57, 0.025, None),
    (1.85, 0.506, (1.5352, 56.09)),
    (-100.592, 0.561, None),  # 5
    (8.152, 0.22, (2.0018, 19.32)),
    (4.984, 0.097, None),
    (-16.1, 0.336, (1.8211, 24.06)),
    (-8.339, 0.546, None),
    (-2.127, 0.621, (1.5352, 56.09)),  # 10
    (-0.975, 0.03, None),
    (8.162, 0.633, (1.5352, 56.09)),
    (2.23, 0.05, None),
    (2.075, 0.32, (1.6713, 19.24)),
    (1.17, 0.635, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.6491e-03, -1.2824e-02, -3.6291e-03, -5.5013e-02, 6.6273e-02, 1.0114e-02, -3.0665e-02),
    3: (0.0, 2.4604e-02, -6.52e-02, 2.1766e-02, -2.2171e-02, -3.6045e-02, 1.1554e-01, -7.3757e-02),
    4: (0.17743, 6.1248e-03, -7.2043e-02, 7.5438e-02, -5.6126e-02, -6.8394e-02, 1.1677e-01, -7.6267e-02),
    5: (0.0, -2.679e-02, 5.0625e-02, -1.3108e-01, 1.2731e-01, -1.5346e-02, -1.2945e-01, 6.5297e-02),
    6: (-10.408, -9.2441e-02, -4.6882e-02, 3.2648e-02, -1.8378e-02, 9.8513e-04, 4.6046e-03, 2.7133e-03),
    7: (0.0, -6.2528e-02, -1.7261e-02, 1.8377e-02, -5.104e-03, -6.3494e-03, 4.2859e-04, 1.384e-03),
    8: (0.0, -3.1754e-02, 4.6597e-02, 4.163e-03, -1.78e-02, 4.2705e-03, 1.6931e-06, -2.508e-06),
    9: (29.568, -5.5032e-02, 3.1257e-02, -1.4944e-02, 1.0629e-02, 2.7341e-04, 2.2022e-06, 1.0844e-06),
    10: (0.52506, 7.4321e-03, 1.4143e-02, -9.8228e-04, -2.1794e-03, -5.345e-04, -3.5818e-05, -1.5127e-06),
    11: (-2.9871, -5.7316e-02, 3.8572e-02, -3.769e-03, -2.4854e-04, -1.0159e-04, 1.0564e-06, 1.4486e-07),
    12: (-29.158, -9.0655e-03, -1.1306e-03, 8.3174e-05, 1.8453e-05, -5.2612e-06, 5.2625e-08, 0.0),
    13: (-14.245, -1.0472e-02, -2.055e-03, 2.468e-05, -5.1195e-05, 5.6232e-06, 2.8762e-07, 0.0),
    14: (-5.6094, -3.7084e-02, 2.8165e-03, -2.9361e-04, 3.2201e-05, 4.5034e-06, -2.8504e-07, -6.5078e-08),
    15: (-4.8356, -3.0294e-02, 3.6107e-03, -7.9834e-05, -1.5369e-05, 5.1446e-07, 9.5512e-08, -1.4435e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241298B1/embodiment-3")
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
