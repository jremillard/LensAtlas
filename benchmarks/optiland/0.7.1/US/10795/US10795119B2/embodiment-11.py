"""US10795119B2/embodiment-11: wide-angle lens, 6 elements, 2.35 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.35 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.689, 0.25, (1.544, 56)),  # 1
    (1.207, 0.643, None),
    (1.841, 0.718, (1.544, 56)),
    (-4.447, -0.042, None),
    (INF, 0.371, None),  # 5: stop
    (3.18, 0.23, (1.669, 19.5)),
    (2.069, 0.2, None),
    (13.893, 0.671, (1.544, 56)),
    (-29.566, 0.325, None),
    (2.93, 0.721, (1.544, 56)),  # 10
    (-1.746, 0.256, None),
    (2.022, 0.4, (1.669, 19.5)),
    (0.92, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.648, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 1.6235e-01, -1.6666e-01, 7.8614e-02, -2.816e-02, 6.7618e-03, -7.759e-04, 0.0, 0.0, 0.0),
    2: (-5.973, 6.8555e-01, -5.6355e-01, 6.075e-01, -5.2768e-01, 2.7992e-01, -5.872e-02, 0.0, 0.0, 0.0),
    3: (2.5741, 1.2318e-02, 5.1574e-02, -2.4555e-01, 6.7213e-01, -8.9908e-01, 5.0453e-01, 0.0, 0.0, 0.0),
    4: (27.237, -3.1476e-02, 2.0593e-01, -5.4873e-01, 2.2949e+00, -4.2178e+00, 3.5374e+00, 0.0, 0.0, 0.0),
    6: (-57.042, -1.5738e-01, -1.3447e-01, -1.4984e-01, 7.0668e-01, -9.6252e-01, 4.5494e-01, 0.0, 0.0, 0.0),
    7: (-1.0, -3.0076e-01, 3.3167e-01, -5.4244e-01, 6.5874e-01, -4.4816e-01, 1.2638e-01, 0.0, 0.0, 0.0),
    8: (30.0, -1.057e-01, 1.9402e-01, -1.3165e-01, 4.2733e-02, -1.0727e-03, -2.6302e-03, 3.3116e-04, 0.0, 0.0),
    9: (-90.0, -2.0158e-01, -5.0759e-02, 2.3022e-01, -2.3022e-01, 1.3429e-01, -3.9274e-02, 4.1942e-03, 0.0, 0.0),
    10: (-31.67, 1.6471e-01, -2.7946e-01, 1.5264e-01, -1.9563e-02, -1.2994e-02, 5.1288e-03, -5.3876e-04, 0.0, 0.0),
    11: (-0.31935, 3.8566e-01, -3.6703e-01, 1.369e-01, 3.6714e-02, -4.8704e-02, 1.644e-02, -2.3909e-03, 1.0966e-04, 3.7543e-06),
    12: (-1.7269, -6.2371e-02, -2.8116e-01, 2.9353e-01, -1.3761e-01, 3.5727e-02, -5.4527e-03, 4.8817e-04, -2.3756e-05, 4.8425e-07),
    13: (-1.0704, -4.2751e-01, 2.3835e-01, -9.6936e-02, 3.0075e-02, -6.9794e-03, 1.1226e-03, -1.1445e-04, 6.5365e-06, -1.5761e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-11")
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
