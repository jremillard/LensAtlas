"""US8441746B2/embodiment-2: wide-angle lens, 6 elements, 1.42 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.42 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.124, 1.17, (1.804, 46.6)),  # 1
    (2.5, 2.449, None),
    (-5.6785, 2.9, (1.621, 24.4)),
    (-1.42899, 0.1, None),
    (INF, 0.016, None),  # 5: stop
    (100.0, 0.45, (1.544, 55.9)),
    (1.21637, 0.132, None),
    (1.23409, 1.113, (1.53, 55.8)),
    (-0.93696, 0.106, None),
    (-0.67832, 0.346, (1.633, 23.4)),  # 10
    (18.5431, 0.285, None),
    (1.78713, 1.511, (1.544, 55.9)),
    (-2.69718, 0.3, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.2293, -1.48254e-02, 6.46417e-03, -6.35613e-04, -6.82952e-05, -2.98794e-15),
    4: (-11.1495, 3.805e-02, 2.83858e-02, -5.26089e-02, 2.4055e-02, -2.96919e-15),
    6: (-80.0, 3.21876e-01, -2.33397e-01, 1.73257e-01, -3.72079e-02, -2.96919e-15),
    7: (-14.8938, -1.64771e-01, 9.72067e-02, 1.5797e-02, 4.09259e-02, -2.96919e-15),
    8: (-9.67896, -1.15571e-01, -5.92601e-02, -1.38754e-01, -1.57663e-01, -2.96919e-15),
    9: (-1.0574, -5.91238e-02, -4.77129e-02, 7.32534e-02, -7.2959e-02, -2.96919e-15),
    10: (-1.8929, -8.51472e-02, 5.42903e-02, 7.83195e-02, 2.98226e-02, -2.96919e-15),
    11: (199.543, 5.00027e-02, 2.43128e-02, -1.39712e-02, -9.45365e-04, 0.0),
    12: (-10.8437, 2.19775e-03, -1.2719e-02, 6.35827e-03, -6.86662e-04, 0.0),
    13: (-21.7061, -9.49479e-02, 4.72332e-02, -1.79913e-02, 2.9647e-03, -2.96919e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441746B2/embodiment-2")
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
