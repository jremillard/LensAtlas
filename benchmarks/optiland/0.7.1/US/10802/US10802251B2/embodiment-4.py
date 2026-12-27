"""US10802251B2/embodiment-4: camera lens, 5 elements, 10.05 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.05 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.378, None),  # 1: stop
    (3.345, 1.734, (1.545, 56)),
    (-6.273, 0.103, None),
    (-2.948, 1.321, (1.584, 28.2)),
    (-6.314, 0.05, None),  # 5
    (7.214, 1.22, (1.614, 26)),
    (4.731, 0.259, None),
    (-21.277, 0.45, (1.66, 20.4)),
    (-12.283, 0.449, None),
    (-10.369, 0.528, (1.607, 26.6)),  # 10
    (14.09, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30436, -3.5871e-03, -1.3853e-03, 8.2202e-04, -5.5094e-04, 1.2964e-04, -1.2546e-05, 0.0),
    3: (0.0071819, 1.8577e-02, -9.594e-03, 2.514e-03, -1.3764e-03, 4.7692e-04, -5.9025e-05, 0.0),
    4: (-2.4292, 5.7242e-02, -2.5029e-02, 8.2219e-03, -2.3185e-03, 4.8426e-04, -4.9141e-05, 0.0),
    5: (6.332, 5.9857e-02, -5.5544e-02, 2.7013e-02, -4.8301e-03, -4.2629e-04, 1.6619e-04, 0.0),
    6: (-4.951, -4.3137e-03, -2.8306e-02, 1.936e-03, 1.1705e-02, -5.6042e-03, 7.7314e-04, 0.0),
    7: (1.8792, -4.7801e-02, 2.6364e-02, -6.0729e-02, 5.687e-02, -2.1169e-02, 2.7368e-03, 0.0),
    8: (-3.3011, -7.128e-03, 2.0676e-03, -2.6483e-03, 1.0121e-02, -8.2585e-03, 2.4845e-03, -2.6191e-04),
    9: (50.0, -4.5124e-02, 4.9526e-02, -1.2156e-02, 1.5209e-02, -2.3115e-02, 1.1039e-02, -1.6796e-03),
    10: (-27.703, -1.4936e-01, 5.1152e-02, 4.294e-02, -5.8107e-02, 2.0717e-02, -9.8631e-04, -4.9837e-04),
    11: (48.104, -9.959e-02, 6.2825e-02, -2.5598e-02, 2.2602e-03, 2.2008e-03, -7.772e-04, 7.5921e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-4")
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
