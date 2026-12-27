"""US9151931B1/embodiment-4: miniature camera lens, 5 elements, 4.23 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.23 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.97, 0.408, (1.535, 55.7)),  # 1
    (-7.917, -0.028, None),
    (INF, 0.157, None),  # 3: stop
    (5.829, 0.268, (1.639, 23.5)),
    (1.841, 0.604, None),  # 5
    (19.079, 0.911, (1.535, 55.7)),
    (100.0, 0.318, None),
    (1.87, 0.517, (1.544, 55.9)),
    (11.181, 0.682, None),
    (-2.316, 0.4, (1.535, 55.7)),  # 10
    (6.33, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.88036, -3.9461e-02, 1.8847e-01, -9.5734e-01, 2.6397e+00, -4.5347e+00, 4.2614e+00, -1.68e+00),
    2: (-1.0, -1.0272e-04, 4.0721e-03, -1.6204e-02, -3.2589e-02, -8.6781e-02, 1.2554e-01, 4.7984e-03),
    4: (-1.0, 1.7401e-04, 7.3149e-02, -2.8126e-02, -7.6547e-02, 7.0522e-03, 2.0766e-01, -1.5045e-01),
    5: (-1.8703, -2.2607e-02, 3.2356e-01, -8.7171e-01, 1.2666e+00, -6.3955e-01, -3.3774e-01, 3.4746e-01),
    6: (-1.0, -6.3433e-02, 9.5684e-02, -1.6429e-01, 1.8009e-01, -1.1619e-01, 3.8421e-02, -4.9738e-03),
    7: (34.676, -2.4297e-01, 1.9838e-01, -1.8047e-01, 1.2512e-01, -5.6676e-02, 1.4661e-02, -1.6989e-03),
    8: (-7.0979, -8.4941e-02, 6.4145e-02, -6.9481e-02, 3.3023e-02, -9.5482e-03, 1.6981e-03, -1.3756e-04),
    9: (1.1848, -3.5222e-02, 6.7277e-02, -5.9965e-02, 2.6816e-02, -6.7055e-03, 9.1946e-04, -5.6341e-05),
    10: (-0.28998, -1.0963e-01, 1.2163e-01, -5.6843e-02, 2.0594e-02, -5.5711e-03, 9.0996e-04, -6.504e-05),
    11: (2.8115, -7.7446e-02, 3.3071e-02, -1.0536e-02, 1.8782e-03, -1.7444e-04, 6.8907e-06, -5.9411e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-4")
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
