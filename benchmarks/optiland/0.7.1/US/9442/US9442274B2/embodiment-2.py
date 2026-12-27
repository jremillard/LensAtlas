"""US9442274B2/embodiment-2: miniature camera lens, 6 elements, 4.03 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.03 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.242, None),  # 1: stop
    (1.933, 0.633, (1.544, 55.9)),
    (-60.922, 0.107, None),
    (3.193, 0.277, (1.65, 21.4)),
    (1.723, 0.576, None),  # 5
    (-227.43, 0.278, (1.535, 55.7)),
    (-3.358, 0.277, None),
    (-1.067, 0.438, (1.544, 55.9)),
    (-1.559, 0.05, None),
    (-13.472, 0.3, (1.65, 21.4)),  # 10
    (-9.408, 0.052, None),
    (1.556, 0.798, (1.544, 55.9)),
    (1.415, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.76, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.92977, -2.4856e-02, 2.3126e-02, -8.1565e-02, 7.7309e-02, -3.8137e-02, -5.3182e-04, 0.0),
    3: (-1.0, -4.681e-02, 2.9468e-02, 4.4285e-02, -1.5581e-01, 1.1532e-01, -3.102e-02, -1.2055e-03),
    4: (-1.0, -1.5164e-01, 1.0858e-01, 5.0867e-02, -2.2126e-01, 1.6843e-01, -3.7201e-02, 0.0),
    5: (-3.9229, -4.5415e-02, 4.8394e-02, 7.1507e-02, -1.9443e-01, 1.5349e-01, -4.4335e-02, 6.2635e-03),
    6: (-1.0, -5.0628e-02, -1.4861e-01, 3.3021e-01, -6.2121e-01, 4.8154e-01, -1.2887e-01, 0.0),
    7: (1.0, 3.3218e-02, -1.118e-01, 2.0947e-01, -3.1867e-01, 2.1789e-01, -5.8375e-02, 0.0),
    8: (-4.8948, -4.9471e-02, 1.1764e-01, -4.105e-02, 5.4138e-03, -1.5332e-03, 3.8277e-04, -9.3346e-04),
    9: (-1.3152, -3.2022e-02, 1.1363e-01, -1.5061e-01, 1.3216e-01, -5.7824e-02, 1.1907e-02, 0.0),
    10: (3.0, 8.1197e-03, -1.6748e-02, 7.8411e-03, -1.8589e-03, 1.0927e-04, -1.1293e-05, 7.357e-06),
    11: (1.8346, 1.8115e-02, -1.9357e-02, 9.2521e-03, -2.8067e-03, 5.728e-04, -9.0275e-05, 2.8116e-08),
    12: (-7.7814, -5.5288e-02, -1.4939e-02, 1.1897e-02, -2.5324e-03, 2.4055e-04, -9.0366e-06, 1.4352e-07),
    13: (-4.2385, -5.4483e-02, 7.5113e-03, -6.1559e-04, -9.2821e-05, 2.8919e-05, -3.1309e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442274B2/embodiment-2")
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
