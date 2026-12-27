"""US9001435B2/embodiment-2: miniature camera lens, 5 elements, 3.72 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.72 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.378, None),  # 1: stop
    (1.379, 0.57, (1.544, 55.9)),
    (7.99, 0.041, None),
    (10.136, 0.23, (1.65, 21.4)),
    (3.927, 0.453, None),  # 5
    (-5.571, 0.33, (1.65, 21.4)),
    (-6.199, 0.42, None),
    (-26.774, 0.343, (1.65, 21.4)),
    (9.752, 0.074, None),
    (1.724, 0.99, (1.535, 55.7)),  # 10
    (1.627, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16145, -3.0608e-02, 1.5658e-01, -4.1559e-01, 5.5099e-01, -3.2489e-01, 3.8917e-02, 0.0),
    3: (-7.9682, -7.874e-02, -1.9455e-01, 1.1853e+00, -2.3043e+00, 1.9787e+00, -6.2407e-01, 0.0),
    4: (-26.606, -1.3471e-01, 3.922e-02, 7.6151e-01, -1.8745e+00, 1.8404e+00, -5.9496e-01, 0.0),
    5: (-9.0598, -2.9333e-02, 1.2857e-01, -8.2906e-03, -5.3389e-02, -1.7488e-01, 4.2674e-01, 0.0),
    6: (-26.869, -1.6466e-01, -2.7535e-01, -1.291e-01, 3.1071e+00, -8.6632e+00, 1.0119e+01, -4.1657e+00),
    7: (-17.405, -1.0982e-01, -8.2462e-02, -8.3356e-01, 3.0549e+00, -4.5437e+00, 3.2842e+00, -8.9252e-01),
    8: (4.8452, 4.0585e-01, -8.3096e-01, 8.4966e-01, -6.2984e-01, 2.6893e-01, -5.3626e-02, 3.5925e-03),
    9: (-7.2692, 1.4758e-01, -2.2973e-01, 1.3346e-01, -5.9668e-02, 2.07e-02, -4.1459e-03, 3.3145e-04),
    10: (-2.8079, -3.7649e-01, 2.5521e-01, -1.0155e-01, 2.6054e-02, -4.1768e-03, 3.7791e-04, -1.4699e-05),
    11: (-2.0457, -2.0375e-01, 1.134e-01, -5.4308e-02, 1.754e-02, -3.3697e-03, 3.4161e-04, -1.3967e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-2")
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
