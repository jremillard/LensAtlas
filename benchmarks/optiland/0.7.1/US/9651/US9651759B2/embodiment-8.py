"""US9651759B2/embodiment-8: miniature camera lens, 6 elements, 3.47 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.47 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.849, 0.317, (1.535, 55.7)),  # 1
    (13.518, 0.103, None),
    (INF, 0.1, None),  # 3: stop
    (2.006, 0.458, (1.544, 55.9)),
    (8.306, 0.1, None),  # 5
    (1.994, 0.18, (1.64, 23.3)),
    (1.985, 0.432, None),
    (-11.311, 0.649, (1.544, 55.9)),
    (-1.454, 0.14, None),
    (-0.813, 0.612, (1.661, 20.4)),  # 10
    (-1.377, 0.1, None),
    (1.349, 0.696, (1.544, 55.9)),
    (1.034, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.402, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6617, -8.1975e-02, 2.6977e-02, -2.6561e-02, 3.9981e-02, -2.3792e-02, 3.4854e-03, 0.0),
    2: (-90.0, -1.7193e-01, 1.009e-01, -1.003e-02, -1.4924e-02, 0.0, 0.0, 0.0),
    4: (-5.6874, -3.7971e-02, -2.9632e-02, 5.3013e-02, -8.9578e-02, 0.0, 0.0, 0.0),
    5: (-90.0, -2.0263e-01, 1.2562e-01, -9.6117e-02, -4.4668e-02, 6.7472e-02, -3.6385e-02, 0.0),
    6: (-7.3216, -1.6569e-01, 1.6269e-01, 3.5609e-04, -1.1779e-01, 5.9281e-02, -4.4587e-05, 0.0),
    7: (-8.5484, -1.5303e-02, -9.654e-03, 1.549e-01, -2.033e-01, 9.8937e-02, -2.1189e-02, 0.0),
    8: (12.307, -8.9691e-02, 2.7782e-02, -2.5297e-02, -1.1095e-02, 5.6803e-03, 6.7531e-02, -4.6265e-02),
    9: (0.15679, -3.2237e-02, 4.7044e-03, 3.2704e-02, 2.5719e-02, -1.2039e-02, -2.5177e-03, 0.0),
    10: (-3.0851, -1.3538e-01, -3.5664e-02, 1.388e-01, -4.1377e-02, -1.0843e-02, 3.2357e-06, -1.225e-03),
    11: (-0.35699, 9.5163e-02, -3.0821e-02, 7.4932e-03, 1.009e-02, -1.3705e-03, -2.1171e-03, 6.1003e-04),
    12: (-4.1377, -1.4129e-01, 5.5091e-02, -3.8222e-02, 2.0929e-02, -6.0245e-03, 8.1686e-04, -4.1758e-05),
    13: (-3.1823, -8.2154e-02, 3.051e-02, -1.0202e-02, 2.4336e-03, -3.663e-04, 2.9323e-05, -9.4171e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-8")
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
