"""US9366847B2/embodiment-6: miniature camera lens, 7 elements, 5.56 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.56 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.45, None),  # 1: stop
    (2.403, 0.684, (1.542, 62.9)),
    (26.1, 0.055, None),
    (-27.412, 0.348, (1.634, 23.8)),
    (-114.348, 0.063, None),  # 5
    (2.97, 0.26, (1.634, 23.8)),
    (2.129, 0.715, None),
    (-50.003, 1.602, (1.535, 55.7)),
    (-2.047, 0.054, None),
    (-1.767, 0.347, (1.639, 23.5)),  # 10
    (-2.235, 0.401, None),
    (-14.883, 0.686, (1.544, 55.9)),
    (-49.65, 0.381, None),
    (12.788, 0.5, (1.535, 55.7)),
    (1.949, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1813, 1.2132e-02, 3.0374e-03, -6.5296e-04, 1.8544e-04, 4.0026e-04, -2.3397e-04, 4.81e-05),
    3: (5.0, -1.8007e-02, 3.1016e-02, -2.0414e-02, 4.7545e-03, 3.5216e-03, -2.8093e-03, 5.9364e-04),
    4: (-20.0, 1.7602e-02, 1.5857e-02, -1.9551e-02, 9.9894e-03, -9.0284e-04, -1.173e-03, 3.6515e-04),
    5: (-1.0, 4.0614e-02, -1.5376e-02, 4.755e-03, -4.5014e-03, 5.3073e-03, -2.5802e-03, 4.8e-04),
    6: (-1.4393, -7.6971e-02, 3.0306e-02, -2.2009e-02, 1.3608e-02, -5.0663e-03, 1.3619e-03, -2.7647e-04),
    7: (-3.2512, -5.5979e-02, 3.5605e-02, -1.8492e-02, 7.088e-03, -3.2849e-04, -1.734e-04, -3.2043e-05),
    8: (-1.0, -1.9923e-02, 9.9231e-03, -2.2781e-02, 2.3805e-02, -1.5228e-02, 5.1929e-03, -6.7214e-04),
    9: (-2.1713, 5.8113e-02, -6.9149e-02, 2.9768e-02, -7.9752e-03, 1.431e-03, -1.832e-04, 1.507e-05),
    10: (-1.2168, 1.7429e-01, -1.2763e-01, 5.7755e-02, -1.7052e-02, 3.2518e-03, -3.5057e-04, 1.4724e-05),
    11: (-4.9363, 9.5272e-02, -7.4941e-02, 3.5033e-02, -1.0742e-02, 2.1626e-03, -2.5246e-04, 1.2558e-05),
    12: (-9.9342, 7.5893e-02, -7.4416e-02, 3.4393e-02, -1.1119e-02, 2.2788e-03, -2.6134e-04, 1.2819e-05),
    13: (-20.0, 1.4884e-02, -2.2606e-02, 6.9648e-03, -1.0599e-03, 9.2994e-05, -4.7387e-06, 1.1372e-07),
    14: (-10.0, -1.4877e-01, 4.34e-02, -5.6536e-03, 3.5101e-04, -5.3341e-06, -4.52e-07, 1.705e-08),
    15: (-7.3715, -6.1044e-02, 1.8517e-02, -3.199e-03, 3.3505e-04, -2.2349e-05, 8.9583e-07, -1.6354e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-6")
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
