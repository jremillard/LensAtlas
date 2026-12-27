"""US9201217B2/embodiment-2: miniature camera lens, 5 elements, 3.93 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (1.4343, 0.67, (1.535, 55.7)),
    (29.3526, 0.071, None),
    (-176.6591, 0.28, (1.633, 23.6)),
    (2.874, 0.29, None),  # 5
    (11.3285, 0.69, (1.546, 55.9)),
    (-31.5121, 0.35, None),
    (-3.8123, 0.63, (1.535, 55.7)),
    (-0.9759, 0.47, None),
    (-0.7644, 0.42, (1.535, 55.7)),  # 10
    (-3.7445, 0.06, None),
    (INF, 0.21, (1.517, 64)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.2781, 9.3864e-03, 4.5911e-02, -1.0249e-01, 1.2582e-01, -3.7221e-02, -3.9071e-02, 0.0, 0.0),
    3: (-90.0, -1.3223e-01, 3.5435e-01, -4.7456e-01, 4.0675e-01, -6.1274e-01, 3.6571e-01, 0.0, 0.0),
    4: (90.0, -1.9177e-01, 6.1262e-01, -6.969e-01, 1.7332e-01, -6.778e-02, 1.2566e-01, 0.0, 0.0),
    5: (-36.9939, 7.6366e-02, 2.0456e-01, -2.79e-01, 4.0583e-01, -5.6925e-01, 3.9783e-01, 0.0, 0.0),
    6: (90.0, -1.8603e-01, -5.0914e-02, 5.6585e-01, -1.6984e+00, 2.1361e+00, -1.1369e+00, 0.0, 0.0),
    7: (90.0, -2.3007e-01, 9.7175e-02, -1.2593e-01, -5.349e-02, 1.2105e-01, -5.2614e-02, 0.0, 0.0),
    8: (6.4514, -3.2838e-01, 1.762e-02, 1.8668e-01, -2.5315e-01, -1.3555e-01, 3.7465e-01, -1.509472e-01, 0.0),
    9: (-0.7895, -6.0208e-03, 7.0032e-02, -6.3554e-02, 2.6913e-02, 2.8565e-03, -3.4819e-04, -1.35118e-03, 0.0),
    10: (-2.4312, 2.4179e-01, -1.1302e-01, -9.1803e-02, 9.6426e-02, -5.4315e-03, -2.7605e-02, 1.2647e-02, -1.7381e-03),
    11: (-62.7242, 1.8092e-01, -1.5412e-01, 5.5985e-02, -9.1657e-03, -2.9531e-05, 1.7189e-04, -8.3176e-06, -8.77e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201217B2/embodiment-2")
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
