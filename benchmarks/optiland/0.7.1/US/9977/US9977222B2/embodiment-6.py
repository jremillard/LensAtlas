"""US9977222B2/embodiment-6: miniature camera lens, 6 elements, 3.92 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.301, None),  # 1: stop
    (1.367, 0.483, (1.544, 55.9)),
    (5.732, 0.117, None),
    (8.976, 0.23, (1.639, 23.3)),
    (2.686, 0.173, None),  # 5
    (INF, 0.032, None),
    (4.789, 0.351, (1.544, 55.9)),
    (-22.549, 0.281, None),
    (-1.755, 0.31, (1.639, 23.3)),
    (-2.066, 0.237, None),  # 10
    (2.787, 0.357, (1.544, 55.9)),
    (2.561, 0.295, None),
    (2.65, 0.603, (1.535, 55.8)),
    (1.615, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.45055, -2.6542e-02, -1.7588e-02, 1.1914e-01, -4.9454e-01, 7.1251e-01, -4.2279e-01, 0.0),
    3: (-5.4007, -1.2343e-01, 2.1354e-01, -3.5633e-01, 6.3664e-01, -8.0996e-01, 3.3622e-01, 0.0),
    4: (-90.0, -2.7112e-01, 7.4281e-01, -1.1026e+00, 1.4849e+00, -1.5314e+00, 7.0493e-01, 0.0),
    5: (-46.7, 4.6944e-02, -4.569e-02, 8.3817e-01, -1.6482e+00, 1.5051e+00, -4.3396e-01, 0.0),
    7: (-0.15649, -1.5983e-01, -7.2869e-02, 4.1132e-01, -1.0005e+00, 1.1333e+00, -3.4795e-01, 0.0),
    8: (33.789, -4.1828e-02, -1.1397e-01, 1.2793e-01, -1.24e-01, -8.306e-02, 3.5867e-01, -1.6221e-01),
    9: (-1.5694, 9.6142e-02, -3.3084e-01, 7.7711e-01, -1.1501e+00, 9.6543e-01, -3.2786e-01, 0.0),
    10: (-2.7587, 5.9182e-02, -3.7988e-01, 8.5004e-01, -1.0617e+00, 8.3945e-01, -3.6514e-01, 6.4096e-02),
    11: (-2.3304, 1.0005e-02, -2.3741e-01, 1.851e-01, -4.7027e-02, -2.799e-02, 1.8361e-02, -2.7186e-03),
    12: (-26.643, 1.2087e-01, -2.8776e-01, 2.3166e-01, -1.1066e-01, 2.9726e-02, -3.9905e-03, 2.0049e-04),
    13: (-1.52, -3.1606e-01, 1.0721e-01, -1.1727e-02, -5.106e-04, 1.3852e-04, 6.3739e-06, -1.3447e-06),
    14: (-1.032, -2.801e-01, 1.328e-01, -5.2062e-02, 1.4843e-02, -2.6799e-03, 2.6455e-04, -1.0688e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977222B2/embodiment-6")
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
