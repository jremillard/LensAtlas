"""US10288845B2/embodiment-4: miniature camera lens, 5 elements, 9.98 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.98 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.949, 2.116, (1.545, 56)),  # 1
    (-10.598, 0.05, None),
    (INF, 0.107, None),  # 3: stop
    (-2.403, 0.2, (1.639, 23.5)),
    (-15.37, 0.089, None),  # 5
    (-56.459, 0.498, (1.544, 56)),
    (-3.112, 0.175, None),
    (-23.142, 0.262, (1.544, 56)),
    (2.323, 0.268, None),
    (1.768, 0.406, (1.66, 20.4)),  # 10
    (2.537, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.36612, -2.9657e-03, 1.4642e-03, -1.3584e-03, 2.914e-04, -1.9457e-05, -1.022e-05, 1.5438e-06),
    2: (23.445, -5.6473e-02, 1.0361e-01, -8.4153e-02, 3.548e-02, -8.0682e-03, 9.2956e-04, -4.1348e-05),
    4: (-11.676, -2.2821e-02, 1.1435e-01, -8.3867e-02, 2.3893e-02, -2.2457e-04, -1.0618e-03, 1.4196e-04),
    5: (97.346, 1.4273e-01, -3.8781e-01, 7.6676e-01, -7.6468e-01, 4.0635e-01, -1.0979e-01, 1.1998e-02),
    6: (99.0, 7.4833e-02, -4.2321e-01, 9.5935e-01, -1.0253e+00, 5.7957e-01, -1.6584e-01, 1.8989e-02),
    7: (-18.308, -2.3988e-02, 7.2454e-02, 1.6796e-01, -3.9712e-01, 3.2106e-01, -1.1422e-01, 1.4916e-02),
    8: (-99.0, -2.3233e-01, 7.1637e-01, -9.6179e-01, 6.8437e-01, -2.6672e-01, 5.2866e-02, -4.3834e-03),
    9: (-22.617, -1.873e-01, 6.526e-01, -9.6398e-01, 7.9329e-01, -3.76e-01, 9.4805e-02, -9.7913e-03),
    10: (-7.0914, -4.7426e-02, 1.7447e-01, -2.4064e-01, 1.8303e-01, -7.88e-02, 1.7755e-02, -1.6196e-03),
    11: (-2.2231, -7.0313e-02, 9.8804e-02, -1.2037e-01, 9.2238e-02, -4.0626e-02, 9.3174e-03, -8.5964e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-4")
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
