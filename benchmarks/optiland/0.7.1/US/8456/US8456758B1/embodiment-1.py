"""US8456758B1/embodiment-1: miniature camera lens, 5 elements, 3.47 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.9103, 0.474, (1.535, 56.3)),
    (10.006, 0.09, None),
    (4.5813, 0.24, (1.65, 21.4)),
    (2.13072, 0.209, None),  # 5
    (3.5713, 0.419, (1.535, 56.3)),
    (19.9398, 0.369, None),
    (-1.04456, 0.361, (1.535, 56.3)),
    (-1.09515, 0.042, None),
    (1.19466, 0.721, (1.535, 56.3)),  # 10
    (1.06391, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.825, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.426527, -8.57719e-03, -4.94448e-03, -1.02706e-01, 1.50728e-01, -1.80996e-01, -2.10085e-02, 0.0),
    3: (14.3813, -1.35316e-01, 8.7008e-02, -1.63315e-01, -6.22715e-02, -2.63369e-02, 6.91512e-03, 0.0),
    4: (-20.9746, -2.44794e-01, 4.43805e-01, -4.98963e-01, 8.90988e-02, 2.18251e-02, 1.65083e-03, 0.0),
    5: (-12.9414, -1.26425e-01, 3.19112e-01, -3.05388e-01, 1.13319e-01, 1.53085e-02, -3.67513e-02, 0.0),
    6: (-31.5158, -1.14787e-01, -9.34186e-02, 1.55311e-01, 6.31904e-02, -2.78326e-01, 3.43775e-01, -1.61568e-01),
    7: (-54.5984, -3.38463e-02, -1.49161e-01, 1.37974e-01, -3.69767e-02, -4.38131e-03, -4.26376e-03, 0.0),
    8: (-6.63394, 1.09953e-01, -4.43842e-01, 4.44819e-01, -1.51132e-01, 1.37147e-02, -1.11709e-02, -2.06352e-03),
    9: (-0.499651, 1.26772e-01, -1.28514e-01, 4.91833e-02, 6.28592e-02, -7.14832e-03, -1.98079e-02, 6.40886e-03),
    10: (-6.23315, -1.50207e-01, 5.35421e-02, -1.25285e-02, 1.65473e-03, 5.12935e-04, -1.84644e-04, 1.2559e-05),
    11: (-4.28872, -8.28257e-02, 2.92006e-02, -7.98614e-03, 1.52709e-03, -1.77843e-04, 9.56474e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-1")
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
