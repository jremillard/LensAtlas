"""US8891178B2/embodiment-4: miniature camera lens, 4 elements, 5.56 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.56 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (6.0326, 0.87, (1.537, 66.97)),  # 1
    (6.8818, 1.028, None),
    (INF, 0.299, None),  # 3: stop
    (-1.86919, 1.5, 1.537),
    (-3.9131, 0.1, None),  # 5
    (2.27331, 2.5, (1.537, 2.57)),
    (-2.16267, 0.254, None),
    (-1.48522, 1.752, 1.617),
    (-4.4671, 2.0, None),
    (INF, 0.55, 1.51),  # 10
    (INF, 1.418, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.78324e-02, -2.77198e-04, 3.29023e-04, -4.88075e-05, 0.0, 0.0),
    2: (-10.0, 3.82209e-02, -3.23085e-03, 3.79112e-03, -1.35041e-03, 0.0, 0.0),
    4: (-1.00535, 5.16948e-02, -4.2372e-02, 3.07797e-02, -2.54888e-02, 1.22684e-02, -2.95526e-03),
    5: (-6.75526, -1.8161e-02, -5.14452e-03, 2.32904e-03, -1.04853e-03, 2.31955e-04, -2.47721e-05),
    6: (-1.3728, -1.61955e-02, 3.58924e-03, -6.47963e-04, 3.14972e-05, 0.0, 0.0),
    7: (-3.0124, 4.95083e-03, 1.9862e-03, -6.2584e-04, 5.14454e-05, 0.0, 0.0),
    8: (-1.90063, 2.75789e-02, -2.92114e-03, 2.177e-04, 1.54204e-06, 0.0, 0.0),
    9: (-7.27942, 1.48217e-02, 1.15813e-03, -2.40348e-04, 7.97357e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-4")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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
