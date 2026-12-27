"""US9488808B1/embodiment-7: miniature camera lens, 6 elements, 5.92 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.92 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.678, 0.923, (1.544, 55.9)),  # 1
    (60.373, 0.02, None),
    (17.5, 0.23, (1.65, 21.4)),
    (3.599, 0.151, None),
    (INF, 0.108, None),  # 5: stop
    (10.602, 0.509, (1.65, 21.4)),
    (10.25, 0.156, None),
    (-9.58, 0.358, (1.544, 55.9)),
    (13.294, 0.322, None),
    (4.35, 0.328, (1.639, 23.5)),  # 10
    (7.201, 1.552, None),
    (-2.683, 0.439, (1.535, 55.7)),
    (-8.057, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.0017, 1.5289e-01, -9.5741e-02, 6.3085e-02, -2.3209e-02, -1.9663e-04, 1.3046e-03, 0.0),
    2: (-25.214, -1.1422e-01, 3.4446e-01, -5.2642e-01, 4.1068e-01, -1.5993e-01, 2.4861e-02, 0.0),
    3: (88.296, -1.5622e-01, 5.3177e-01, -7.616e-01, 6.1589e-01, -2.5519e-01, 4.0175e-02, 0.0),
    4: (7.943, -1.337e-01, 3.573e-01, -3.7104e-01, 2.3613e-01, 9.7561e-02, -1.4707e-01, 0.0),
    6: (-74.486, -1.3215e-01, 2.0105e-01, -2.4703e-02, 1.1372e-02, -1.9883e-03, -2.1109e-02, 0.0),
    7: (85.444, -1.9751e-01, 3.1936e-01, -1.5359e-01, -6.1386e-02, 2.369e-01, -1.353e-01, 0.0),
    8: (-84.656, -1.9802e-01, 4.8022e-01, -5.572e-01, 2.7995e-01, 3.654e-02, -5.0443e-02, 0.0),
    9: (-17.966, -1.1518e-01, 4.1081e-01, -5.5767e-01, 4.0188e-01, -1.5265e-01, 2.5176e-02, 0.0),
    10: (-6.2768, -1.8892e-01, 1.7371e-01, -9.3445e-02, 2.6532e-02, -3.0836e-03, -3.8116e-04, 0.0),
    11: (-4.5916, -1.2739e-01, 9.3786e-02, -5.5451e-02, 3.3766e-02, -1.51e-02, 3.5301e-03, -3.3843e-04),
    12: (0.14708, -1.0821e-01, 1.0694e-01, -6.119e-02, 1.9177e-02, -2.9566e-03, 1.9341e-04, -2.3956e-06),
    13: (-6.8796, -1.2476e-01, 9.0623e-02, -4.0519e-02, 9.7488e-03, -1.197e-03, 4.7192e-05, 2.1709e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-7")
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
