"""US9429737B2/embodiment-6: miniature camera lens, 6 elements, 3.55 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.55 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.656, 0.325, (1.566, 61.1)),  # 1
    (2.752, 0.089, None),
    (INF, -0.025, None),  # 3: stop
    (1.514, 0.372, (1.535, 56.3)),
    (3.888, 0.208, None),  # 5
    (-12.33, 0.411, (1.535, 56.3)),
    (-2.572, 0.19, None),
    (-1.001, 0.389, (1.65, 21.4)),
    (-2.04, 0.05, None),
    (1.725, 0.276, (1.544, 55.9)),  # 10
    (3.976, 0.517, None),
    (2.141, 0.776, (1.544, 55.9)),
    (1.421, 0.492, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.43, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (4.2948, -5.3764e-02, 7.6989e-02, -1.3702e-01, 9.7621e-02, -4.4114e-02, 0.0, 0.0),
    2: (-19.971, -2.8956e-01, 8.4178e-01, -1.4866e+00, 1.3416e+00, -5.0718e-01, 0.0, 0.0),
    4: (-7.1166, -2.7054e-01, 6.1799e-01, -1.4504e+00, 1.3445e+00, -6.0009e-01, 0.0, 0.0),
    5: (-1.1307, -2.3343e-01, -2.0297e-01, 6.3946e-02, -2.3253e-01, 5.0831e-02, 4.4139e-01, 0.0),
    6: (3.0, -2.1361e-01, -1.6889e-01, -1.2225e-01, -5.8906e-02, -2.2991e-02, 5.4529e-01, 0.0),
    7: (1.9482, -2.1431e-01, -9.1265e-02, 1.4366e-01, 7.2356e-02, -2.6183e-01, 1.653e-01, 0.0),
    8: (-2.0493, -2.2537e-01, 1.0985e-01, 4.9762e-01, -6.5566e-01, 4.6886e-01, -1.6181e-01, 0.0),
    9: (1.9495, -1.8783e-01, 3.105e-01, -3.5702e-02, -9.984e-02, 1.1468e-01, -2.552e-02, 0.0),
    10: (-7.8073, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-9.6384, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-3.3284, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-6")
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
