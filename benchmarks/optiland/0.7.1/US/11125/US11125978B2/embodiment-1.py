"""US11125978B2/embodiment-1: wide-angle lens, 7 elements, 5.73 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.73 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.885, 0.375, (1.667, 19.5)),  # 1
    (-10.789, 0.082, None),
    (2.566, 0.833, (1.544, 55.9)),
    (7.149, 0.238, None),
    (INF, 0.391, None),  # 5: stop
    (-20.973, 0.668, (1.544, 55.9)),
    (-4.528, -0.368, None),
    (INF, 0.583, None),
    (-7.988, 0.43, (1.635, 22.1)),
    (100.0, 0.545, None),  # 10
    (-8.377, 0.693, (1.562, 42.5)),
    (11.742, 0.066, None),
    (2.246, 0.765, (1.544, 55.9)),
    (97.348, 1.069, None),
    (9.13, 0.65, (1.544, 55.9)),  # 15
    (2.128, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-56.241, 5.3384e-03, 2.5876e-04, -1.2701e-04, 2.1198e-05, -8.7982e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-42.666, 1.0988e-02, -1.3572e-03, 2.8772e-04, -4.2239e-05, 4.8482e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0123, -1.8135e-03, 2.8525e-03, -9.6717e-04, -5.3592e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.3909, -7.8413e-03, 4.8382e-04, -1.4385e-03, 2.5609e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.6191e-02, 3.2112e-03, -1.2045e-02, 1.07e-02, -4.8068e-03, 7.7109e-04, 0.0, 0.0, 0.0),
    7: (0.33599, -2.9921e-02, 1.6883e-04, 1.8052e-03, -9.7244e-04, -7.9232e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -5.0413e-02, 8.5223e-03, -1.0226e-02, 1.4048e-02, -9.1449e-03, 2.6304e-03, -2.9333e-04, 0.0, 0.0),
    10: (0.0, -1.5736e-02, -8.6706e-03, 8.4859e-03, -3.3492e-03, 6.4114e-04, -6.2299e-05, 3.6757e-06, 0.0, 0.0),
    11: (-4.6333, 1.852e-02, -8.6238e-03, -3.8044e-05, 1.0388e-03, -3.2372e-04, 4.1246e-05, -2.0843e-06, 2.0525e-08, 0.0),
    12: (0.0, -9.3713e-02, 3.9478e-02, -1.4326e-02, 3.6068e-03, -5.473e-04, 4.8811e-05, -2.4317e-06, 5.4083e-08, 0.0),
    13: (-6.351, -1.7797e-03, 4.925e-03, -4.6552e-03, 1.4141e-03, -2.4096e-04, 2.5142e-05, -1.5727e-06, 5.3817e-08, -7.7268e-10),
    14: (-85.06, 6.7055e-02, -2.5281e-02, 4.8406e-03, -5.9437e-04, 4.8958e-05, -2.6658e-06, 8.9687e-08, -1.6198e-09, 1.1155e-11),
    15: (0.19375, -5.6031e-02, 4.0037e-03, 1.063e-03, -2.4571e-04, 2.3126e-05, -1.2064e-06, 3.6303e-08, -5.8956e-10, 3.9947e-12),
    16: (-0.97618, -7.0647e-02, 1.4173e-02, -2.1965e-03, 2.3673e-04, -1.7047e-05, 7.929e-07, -2.2652e-08, 3.5946e-10, -2.4184e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-1")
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
