"""US12730281B2/embodiment-4: camera lens, 4 elements, 14.58 mm, f/2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.58 / 2.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.524, None),  # 1: stop
    (5.9392, 1.321, (1.562, 44.6)),
    (-3.7233, 0.1, None),
    (-13.5, 0.35, (1.614, 25.6)),
    (-6.4118, 0.162, None),  # 5
    (11.4981, 0.3, (1.587, 28.3)),
    (1.5453, 0.738, None),
    (-13.1944, 0.429, (1.534, 56)),
    (-5.7612, 0.032, None),
    (INF, 0.3, None),  # 10
    (INF, 14.3, (1.545, 56.1)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.822, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-3.16635, -7.8439835e-05, 4.0093442e-04, -2.8408411e-04, -1.3562097e-05, 5.5562622e-05, -1.9500452e-05, 3.1808648e-06, -2.5935323e-07, 8.611645e-09, 0.0, 0.0),
    3: (-4.37777, 6.1659652e-02, -5.4445194e-02, 3.0327914e-02, -1.1018514e-02, 2.6671572e-03, -4.2902703e-04, 4.4221926e-05, -2.650002e-06, 7.0394021e-08, 0.0, 0.0),
    4: (-67.623, 7.726921e-02, -5.4008061e-02, 7.445473e-03, 2.1808494e-02, -1.9356972e-02, 8.449732e-03, -2.3004409e-03, 4.0859901e-04, -4.6129474e-05, 3.0048754e-06, -8.5890545e-08),
    5: (0.0, 7.4210135e-02, -5.7527305e-02, 3.8892116e-02, -5.3607132e-03, -7.2899565e-03, 5.1946365e-03, -1.7718681e-03, 3.6562715e-04, -4.6262905e-05, 3.3005208e-06, -1.0142497e-07),
    6: (0.0, -1.0959523e-01, 1.0103273e-01, -2.6890133e-02, -1.4702365e-02, 1.6295537e-02, -7.3703391e-03, 2.0664686e-03, -3.8574174e-04, 4.7022769e-05, -3.3974781e-06, 1.1036734e-07),
    7: (-4.71611, -8.832714e-02, 1.1854496e-01, -7.0114804e-02, 1.7047232e-02, 1.972274e-03, -2.5084734e-03, 7.1312642e-04, -9.3283166e-05, 4.7800221e-06, 0.0, 0.0),
    8: (0.0, -3.2282416e-03, -1.2515571e-02, 3.0817044e-02, -2.5113477e-02, 1.1282171e-02, -3.1085481e-03, 5.3277656e-04, -5.1916108e-05, 2.1472389e-06, 0.0, 0.0),
    9: (-17.1816, -6.6906822e-03, -5.0792911e-03, 1.4875648e-02, -1.1349022e-02, 4.7295189e-03, -1.1452077e-03, 1.6089399e-04, -1.1929893e-05, 3.3161866e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-4")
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
