"""US9235027B2/embodiment-8: miniature camera lens, 6 elements, 3.69 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.69 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.26, None),  # 1: stop
    (1.512, 0.477, (1.55, 56)),
    (7.587, 0.089, None),
    (2.377, 0.23, (1.639, 23.5)),
    (1.456, 0.35, None),  # 5
    (-58.133, 0.555, (1.55, 56)),
    (-2.638, 0.28, None),
    (-0.787, 0.3, (1.639, 23.5)),
    (-1.098, 0.03, None),
    (1.54, 0.415, (1.55, 56)),  # 10
    (4.338, 0.29, None),
    (-4.685, 0.504, (1.535, 55.7)),
    (4.041, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.508, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.055914, 9.3012e-03, 3.0382e-02, -4.1783e-02, 5.9125e-02, -1.7197e-02, 1.1168e-02, -1.454e-02),
    3: (2.0874, -1.2608e-01, 3.076e-01, -3.8206e-01, 2.5566e-01, -6.9e-02, -1.2319e-02, -2.5712e-02),
    4: (-24.848, -1.1685e-01, 1.9211e-01, -1.7697e-01, 2.0806e-02, -1.9295e-02, 1.3205e-02, -3.8172e-02),
    5: (-4.6249, -4.4367e-02, 2.1646e-01, -1.2569e-01, 8.419e-03, 1.3115e-02, 1.2717e-02, 1.3495e-02),
    6: (-1.0, -8.3827e-02, 3.864e-02, -8.0143e-02, 1.0282e-01, -1.3831e-02, 4.4641e-02, -2.8123e-02),
    7: (3.5337, -5.2403e-02, 9.2661e-02, -1.9421e-01, 3.2262e-01, -3.1996e-01, 1.9672e-01, -4.5687e-02),
    8: (-3.2535, -1.0814e-02, 3.2529e-02, 1.3923e-02, -5.7565e-03, -1.7557e-04, -8.5839e-04, -3.101e-04),
    9: (-1.0392, 1.0137e-01, -1.392e-02, 2.4374e-02, -6.8419e-03, -7.9766e-04, -4.373e-05, 0.0),
    10: (-11.464, -3.1221e-03, -1.7165e-01, 1.496e-01, -8.2533e-02, 2.491e-02, -3.6516e-03, 2.4794e-04),
    11: (-2.9962, 7.8925e-03, -1.5809e-01, 1.1128e-01, -4.5112e-02, 1.2252e-02, -1.932e-03, 1.2224e-04),
    12: (1.3779, -1.0821e-02, -7.9059e-02, 7.6862e-02, -2.8229e-02, 5.2171e-03, -4.8028e-04, 1.7147e-05),
    13: (-1.0, -8.2669e-02, -1.4811e-02, 3.1772e-02, -1.4846e-02, 3.2595e-03, -3.4252e-04, 1.3832e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-8")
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
