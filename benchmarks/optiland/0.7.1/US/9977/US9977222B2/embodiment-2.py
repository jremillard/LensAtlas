"""US9977222B2/embodiment-2: miniature camera lens, 6 elements, 4.02 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.02 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.465, 0.526, (1.545, 56.1)),  # 1
    (15.483, -0.009, None),
    (INF, 0.059, None),  # 3: stop
    (6.457, 0.23, (1.639, 23.5)),
    (2.515, 0.344, None),  # 5
    (19.084, 0.371, (1.545, 56.1)),
    (-16.706, 0.177, None),
    (-2.876, 0.413, (1.639, 23.5)),
    (-3.876, 0.203, None),
    (2.796, 0.406, (1.545, 56.1)),  # 10
    (2.555, 0.289, None),
    (2.11, 0.664, (1.545, 56.1)),
    (1.555, 0.5, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.348, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.23473, 6.572e-03, -2.0886e-03, 4.8999e-02, -2.0754e-01, 2.7555e-01, -1.7444e-01, 0.0),
    2: (-56.679, -2.1104e-01, 6.9743e-01, -1.4354e+00, 1.6786e+00, -1.0926e+00, 2.6428e-01, 0.0),
    4: (-28.826, -2.908e-01, 1.0948e+00, -2.4033e+00, 3.5034e+00, -2.8733e+00, 1.0114e+00, 0.0),
    5: (0.3328, -1.5011e-01, 5.4164e-01, -1.09e+00, 1.6296e+00, -1.2252e+00, 4.4076e-01, 0.0),
    6: (-89.109, -1.4334e-01, -8.2206e-02, 2.9417e-01, -8.7703e-01, 1.2399e+00, -5.0438e-01, 0.0),
    7: (-61.09, -1.7607e-01, 3.3854e-02, -1.7062e-01, 2.0439e-01, 1.9365e-01, -2.4087e-01, 4.6813e-02),
    8: (6.1434, -1.1649e-01, 3.4257e-01, -9.0874e-01, 1.6622e+00, -1.3035e+00, 3.751e-01, 0.0),
    9: (-7.0231, -1.3673e-01, 1.4499e-01, -1.8456e-01, 2.9055e-01, -2.1462e-01, 6.9863e-02, -8.3673e-03),
    10: (-1.6502, -4.8836e-02, -8.3355e-02, 6.5141e-02, -4.2164e-02, 2.109e-02, -5.8257e-03, 6.5048e-04),
    11: (-25.606, 8.0931e-02, -1.1345e-01, 5.7874e-02, -1.9288e-02, 4.1481e-03, -5.2363e-04, 2.9082e-05),
    12: (-1.9421, -3.3828e-01, 2.2923e-01, -1.0779e-01, 3.2041e-02, -5.5292e-03, 5.0742e-04, -1.9242e-05),
    13: (-0.94835, -2.7766e-01, 1.5001e-01, -6.4079e-02, 1.7405e-02, -2.8098e-03, 2.4666e-04, -9.0253e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-2")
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
