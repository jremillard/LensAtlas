"""US9488807B2/embodiment-7: miniature camera lens, 5 elements, 4.96 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.96 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.772, 1.683, (1.537, 55.9)),  # 1
    (7.838, 0.07, None),
    (INF, 0.387, None),  # 3: stop
    (2.145, 0.42, (1.62, 23.5)),
    (2.027, 0.442, None),  # 5
    (16.391, 0.609, (1.527, 55.7)),
    (12.911, 0.221, None),
    (4.403, 1.093, (1.527, 55.7)),
    (-3.207, 0.337, None),
    (-9.364, 0.35, (1.527, 55.7)),  # 10
    (1.963, 0.5, None),
    (INF, 0.3, (1.51, 64.2)),
    (INF, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1498, 1.5728e-02, -2.1945e-03, 4.4014e-04, -8.196e-05, -8.1626e-06, 4.1609e-06, -5.6404e-07),
    2: (-8.1059, -1.8954e-02, -2.0771e-02, 5.4103e-02, -6.5808e-02, 4.3681e-02, -1.5123e-02, 2.1352e-03),
    4: (-4.2878, -1.8859e-03, -4.9856e-03, -2.095e-02, 1.6838e-02, -5.6891e-03, 6.0858e-04, 6.5062e-05),
    5: (-3.6959, 2.3201e-02, -1.3212e-02, -9.4716e-03, 9.1437e-03, -2.5769e-03, 2.0708e-04, 1.7128e-05),
    6: (-90.0, -2.607e-02, 2.1218e-02, -1.4062e-02, 9.4247e-03, -4.8108e-03, 1.4715e-03, -1.7425e-04),
    7: (10.454, -6.8957e-02, -1.3791e-02, 2.2784e-02, -1.9531e-02, 1.1043e-02, -3.4688e-03, 4.5836e-04),
    8: (-79.485, 8.7115e-02, -1.4591e-01, 1.2418e-01, -7.9295e-02, 3.1397e-02, -6.8934e-03, 6.3643e-04),
    9: (-14.725, 8.7197e-02, -3.6469e-02, 5.8942e-03, 2.9795e-04, -2.864e-04, 4.3633e-05, -2.2468e-06),
    10: (-1.0, -5.125e-03, -4.1257e-02, 3.0282e-02, -9.5246e-03, 1.5802e-03, -1.3476e-04, 4.6566e-06),
    11: (-0.54645, -1.4261e-01, 5.0095e-02, -1.673e-02, 4.0015e-03, -6.3232e-04, 5.6392e-05, -2.0975e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488807B2/embodiment-7")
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
