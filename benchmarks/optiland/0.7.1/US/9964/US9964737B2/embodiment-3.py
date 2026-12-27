"""US9964737B2/embodiment-3: miniature camera lens, 6 elements, 3.953 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.953 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.025, None),  # 1: stop
    (3.81542436, 0.6, (1.544, 55.96)),
    (34.50280757, 0.0, None),
    (INF, 0.177, None),
    (6.321748832, 0.3, (1.642, 22.46)),  # 5
    (3.097121294, 0.23, None),
    (4.689857455, 0.632, (1.544, 55.96)),
    (-9.663099713, 0.421, None),
    (-1.661206776, 0.9, (1.544, 55.96)),
    (-0.99472581, 0.05, None),  # 10
    (8.954465809, 0.383, (1.642, 22.46)),
    (-3.463604208, 0.05, None),
    (-1288.388647, 0.4, (1.642, 22.46)),
    (1.106045615, 0.648, None),
    (INF, 0.42, (1.517, 64.13)),  # 15
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-18.59569, 5.397186e-02, -1.029929e-01, 1.157681e-01, 9.381219e-02, -5.561517e-01, 7.679582e-01, -4.744245e-01, 1.112092e-01),
    3: (-90.0, -6.874496e-02, 1.292817e-01, -3.776106e-01, 5.379544e-01, -4.77066e-01, 2.266518e-01, -4.473772e-02, 0.0),
    5: (-58.27763, -1.044717e-01, 1.546611e-01, -3.548482e-01, 4.135343e-01, -2.959291e-01, 9.389031e-02, -6.632552e-03, 0.0),
    6: (-22.01045, -4.674811e-02, 6.43147e-02, -1.088303e-01, 9.508887e-02, -5.66234e-02, 1.824209e-02, -2.220511e-03, 0.0),
    7: (-30.71565, -4.788171e-02, 2.656855e-02, -5.533747e-02, 5.527797e-02, -3.669403e-02, 1.327483e-02, -1.805507e-03, 0.0),
    8: (-68.6833, -6.97597e-02, 2.708669e-02, -3.181018e-02, 9.933762e-03, 6.653198e-03, -4.496588e-03, 7.317763e-04, 0.0),
    9: (-2.240268, -1.094048e-01, 1.554384e-01, -2.041498e-01, 1.739659e-01, -7.519769e-02, 1.554354e-02, -1.225014e-03, 0.0),
    10: (-2.010374, -6.043545e-02, 7.567328e-02, -8.829741e-02, 5.818714e-02, -1.918167e-02, 3.047731e-03, -1.827837e-04, 0.0),
    11: (-13.33877, -9.543444e-02, 8.483173e-02, -3.554425e-02, 8.653885e-03, -1.534608e-03, 1.910173e-04, -1.13571e-05, 0.0),
    12: (-90.0, -3.367125e-02, 6.945227e-02, -3.327932e-02, 7.762124e-03, -9.931372e-04, 6.721175e-05, -1.891201e-06, 0.0),
    13: (-89.99932, 1.008296e-01, -5.300271e-02, 1.322364e-02, -1.774737e-03, 1.205295e-04, -3.102724e-06, -1.158597e-08, 0.0),
    14: (-5.643945, 5.893671e-03, -1.025863e-02, 3.031928e-03, -5.199253e-04, 5.578526e-05, -3.488861e-06, 9.462409e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9964737B2/embodiment-3")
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
