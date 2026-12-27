"""US9019635B2/embodiment-4: miniature camera lens, 6 elements, 4.51 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.51 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.352, None),  # 1: stop
    (1.853, 0.746, (1.572, 55.2)),
    (15.745, 0.06, None),
    (-19.407, 0.215, (1.64, 23.3)),
    (8.941, 0.468, None),  # 5
    (21.829, 0.423, (1.64, 23.3)),
    (86.509, 0.302, None),
    (-1.542, 0.25, (1.64, 23.3)),
    (-2.269, 0.03, None),
    (7.0, 1.13, (1.572, 55.2)),  # 10
    (-1.812, 0.579, None),
    (-1.632, 0.4, (1.535, 55.7)),
    (8.075, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.351, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.21338, -1.7058e-03, -5.5709e-03, 9.7222e-03, -1.9682e-02, 1.5323e-02, -6.7607e-03),
    3: (-1.0, -6.1351e-02, 5.9396e-02, -8.3004e-03, -4.4229e-02, 3.0996e-02, -7.9932e-03),
    4: (-22.783, -6.2574e-02, 1.5609e-01, -1.0045e-01, 9.7504e-03, 2.9046e-02, -1.0377e-02),
    5: (4.4683, -1.8317e-02, 9.3995e-02, -6.0048e-02, 1.5484e-02, 3.5411e-03, 7.1008e-03),
    6: (-1.0, -1.2664e-01, -1.8897e-02, -1.2293e-02, 3.0394e-03, -1.0612e-02, 1.5373e-02),
    7: (-1.0, -7.7997e-02, -2.2737e-02, 1.696e-02, -4.7022e-03, -3.5135e-03, 3.6075e-03),
    8: (-2.1264, 2.1995e-01, -1.8219e-01, 1.3951e-01, -7.7541e-02, 2.3205e-02, -2.9427e-03),
    9: (-6.276, 1.1331e-01, -6.8791e-02, 4.4231e-02, -2.0502e-02, 4.851e-03, -4.4455e-04),
    10: (-1.0, -7.0161e-02, 4.1094e-02, -1.7553e-02, 3.5266e-03, -8.1573e-05, -3.8794e-05),
    11: (-3.0064, -1.9944e-02, 3.5999e-03, 9.5894e-03, -4.4407e-03, 7.5741e-04, -4.7118e-05),
    12: (-3.1195, -3.2657e-03, 7.095e-03, -1.0027e-03, 1.4883e-05, 6.0331e-06, -3.3714e-07),
    13: (-1.4377, -1.6303e-02, 3.2525e-03, -7.2651e-04, 9.3892e-05, -6.3203e-06, 1.6907e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-4")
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
