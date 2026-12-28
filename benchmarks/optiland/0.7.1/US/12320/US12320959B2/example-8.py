"""US12320959B2/example-8: miniature camera lens, 5 elements, 2.44 mm, f/1.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.44 / 1.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.7128, 0.4203, (1.62, 23.5)),
    (4.3151, 0.2421, None),
    (-10.5328, 0.22, (1.63, 20.4)),
    (-21.8161, 0.2235, None),  # 5
    (3.815, 0.3549, (1.63, 20.4)),
    (186.6171, 0.2448, None),
    (-1.3411, 0.6649, (1.62, 23.5)),
    (-0.9309, 0.03, None),
    (1.4358, 0.4867, (1.62, 23.5)),  # 10
    (0.8085, 0.5397, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.2631, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.856, 4.1807e-02, -1.742e-01, 1.4739e+00, -7.9201e+00, 2.455e+01, -4.6021e+01, 5.0992e+01, -3.0801e+01, 7.8096e+00),
    3: (-95.5881, 8.3557e-02, -1.0861e-01, -8.8599e-01, 3.9136e+00, -9.0083e+00, 1.1649e+01, -8.424e+00, 3.1614e+00, -4.7336e-01),
    4: (92.6518, -8.8237e-02, 2.8567e-01, -1.8629e+00, 6.671e+00, -1.4156e+01, 1.7163e+01, -1.0355e+01, 1.9415e+00, 3.6647e-01),
    5: (99.0, -1.027e-01, -3.1769e-01, 2.2082e+00, -8.1708e+00, 1.8599e+01, -2.7081e+01, 2.5023e+01, -1.3444e+01, 3.1745e+00),
    6: (-20.7715, -1.9392e-01, 2.6257e-01, -1.7946e+00, 3.2506e+00, -2.2397e-01, -1.0697e+01, 1.8981e+01, -1.3501e+01, 3.6013e+00),
    7: (99.0, -8.9316e-02, -1.094e-01, 2.3223e-02, -8.2737e-01, 3.3257e+00, -6.4237e+00, 7.0423e+00, -3.9764e+00, 8.8828e-01),
    8: (0.0215, 1.8882e-01, -4.2578e-01, 6.5587e-01, -2.9415e-01, -1.1617e+00, 3.1387e+00, -3.1921e+00, 1.4851e+00, -2.6454e-01),
    9: (-1.8511, 3.6555e-02, -1.6761e-01, -1.2263e-01, 1.0845e+00, -2.2584e+00, 2.5792e+00, -1.7006e+00, 6.0135e-01, -8.7623e-02),
    10: (-0.6412, -2.4852e-01, 2.5324e-02, 1.3625e-01, -2.2415e-01, 1.9181e-01, -1.0287e-01, 3.4777e-02, -6.6921e-03, 5.5184e-04),
    11: (-3.6464, -9.1897e-02, 5.6253e-02, -3.031e-02, 8.4717e-03, 3.642e-04, -1.0467e-03, 2.9426e-04, -3.0191e-05, 6.7302e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12320959B2/example-8")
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
