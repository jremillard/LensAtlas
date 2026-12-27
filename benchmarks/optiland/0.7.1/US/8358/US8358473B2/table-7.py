"""US8358473B2/table-7: miniature camera lens, 4 elements, 3.38 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.38 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.32589, 0.461, (1.544, 55.9)),  # 1
    (14.275, 0.05, None),
    (INF, 0.02, None),  # 3: stop
    (2.41398, 0.23, (1.65, 21.4)),
    (1.26524, 0.544, None),  # 5
    (-2.26485, 0.512, (1.544, 55.9)),
    (-1.92279, 0.521, None),
    (1.26151, 0.632, (1.535, 56.3)),
    (1.1187, 0.6, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.0106828, 2.23769e-02, 2.27375e-02, 4.35646e-02, -1.56208e-02, 0.0, 0.0),
    2: (-34.0769, -3.48808e-02, 2.72496e-01, -5.4938e-01, 3.64034e-01, 0.0, 0.0),
    4: (-32.6928, 7.72565e-02, -2.22905e-01, 3.81232e-01, -7.20717e-01, 0.0, 0.0),
    5: (1.63897, -2.52437e-01, 2.24639e-01, -6.89445e-01, 7.42416e-01, -1.27804e+00, 0.0),
    6: (-2.35841, -2.63179e-01, 1.39406e-01, -3.3401e-01, 1.82712e-01, 4.12067e-01, 0.0),
    7: (-0.0358077, -4.06146e-01, 4.78663e-01, -5.43624e-01, 2.62151e-01, 0.0, 0.0),
    8: (-5.00438, -2.37944e-01, 1.08376e-01, -2.13673e-02, 2.89959e-04, 6.69087e-04, -8.17958e-05),
    9: (-3.97936, -1.50752e-01, 6.63485e-02, -2.53286e-02, 6.39604e-03, -1.00129e-03, 7.79899e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-7")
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
