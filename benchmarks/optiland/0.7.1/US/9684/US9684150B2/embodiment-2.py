"""US9684150B2/embodiment-2: miniature camera lens, 5 elements, 2.208 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.208 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.077, None),  # 1: stop
    (1.596346118, 0.415, (1.544, 56.09)),
    (9.799679026, 0.241, None),
    (27.20048327, 0.2, (1.642, 22.46)),
    (4.927306298, 0.165, None),  # 5
    (-2.217991739, 0.437, (1.544, 56.09)),
    (-0.601631668, 0.081, None),
    (-0.494558059, 0.452, (1.544, 56.07)),
    (-0.648544758, 0.05, None),
    (0.799335648, 0.273, (1.642, 22.46)),  # 10
    (0.510023804, 0.4, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.109412, 9.304664e-02, 1.147991e-01, -1.008077e+00, 4.544794e-01, 4.670731e+00, -9.479757e+00),
    3: (46.20255, -1.435205e-01, -4.737235e-01, 4.023246e-01, -5.352139e-01, -1.984102e+00, 2.204165e+00),
    4: (44.8696, -4.742374e-01, -3.264273e-01, -1.458574e+00, 6.656522e-01, 5.458079e+00, -4.363747e+00),
    5: (27.83394, -1.928007e-01, -2.433524e-01, -5.46749e-02, -2.892558e-01, 2.300004e+00, -2.185685e+00),
    6: (2.949427, 2.003928e-02, 1.501239e-01, -1.956053e-01, -2.539232e-01, 3.836308e-01, 5.44763e-02),
    7: (-2.07893, -1.22175e-01, 1.950643e-03, 2.021436e-01, 7.079253e-02, -4.468861e-02, 9.870236e-02),
    8: (-2.256121, 1.425898e-02, -9.963158e-02, 9.770893e-02, 8.265853e-02, 2.800455e-01, -2.404995e-01),
    9: (-2.967358, -2.409051e-01, 5.25018e-02, 1.440424e-02, -3.255741e-02, -1.471224e-02, 4.509015e-02),
    10: (-2.887789, -3.28865e-01, 1.374134e-01, 6.682644e-03, -3.558624e-02, 1.283734e-02, -1.634119e-03),
    11: (-2.873549, -2.402465e-01, 1.259234e-01, -4.02008e-02, 3.963189e-03, 3.428511e-04, -5.037307e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9684150B2/embodiment-2")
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
