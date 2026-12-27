"""US9195030B2/embodiment-7: miniature camera lens, 6 elements, 4.04 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.04 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.638, 0.352, (1.542, 62.9)),  # 1
    (1.481, 0.2, None),
    (INF, -0.066, None),  # 3: stop
    (1.48, 0.41, (1.544, 55.9)),
    (4.094, 0.172, None),  # 5
    (INF, 0.4, (1.544, 55.9)),
    (-2.673, 0.126, None),
    (-1.269, 0.74, (1.639, 23.5)),
    (-3.374, 0.172, None),
    (2.047, 0.555, (1.544, 55.9)),  # 10
    (10.604, 0.775, None),
    (14.796, 0.386, (1.535, 55.7)),
    (1.953, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.312, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.93204, -5.9141e-02, -3.3653e-02, 2.9295e-01, -6.9881e-01, 7.297e-01, -3.0317e-01, 0.0),
    2: (-0.62675, -2.0688e-01, 1.4799e-01, 3.3886e-02, -3.2429e-01, 3.3761e-01, -2.0969e-01, 0.0),
    4: (-5.6314, -2.9545e-02, 2.8388e-03, -5.3913e-01, 1.284e+00, -1.6469e+00, 7.2561e-01, 0.0),
    5: (-18.411, -8.8579e-02, -1.9014e-01, 6.5909e-02, -1.4636e-01, 2.237e-01, -4.9512e-03, 0.0),
    6: (-1.0, -1.4247e-01, -6.393e-02, -2.9749e-01, 2.7538e-01, 3.5397e-01, -2.7736e-01, 0.0),
    7: (-8.2366, -8.9235e-02, -1.2475e-01, 1.5778e-01, -2.5382e-02, -5.3508e-02, 3.6011e-02, 0.0),
    8: (-1.0487, 1.1575e-01, -2.1046e-01, 5.9242e-01, -8.058e-01, 5.37e-01, -1.3524e-01, 0.0),
    9: (-2.1803, -8.47e-02, 1.7099e-01, -1.3293e-01, 7.5439e-02, -2.3177e-02, 2.6689e-03, 0.0),
    10: (-14.448, 2.1864e-02, -1.6164e-02, -9.3716e-04, 3.4849e-03, -1.1943e-03, 1.4738e-04, -5.2919e-06),
    11: (-2.9181, 2.8569e-02, -1.336e-02, -7.0042e-03, 6.7956e-03, -2.0434e-03, 2.7438e-04, -1.4069e-05),
    12: (20.834, -1.7755e-01, 1.1422e-01, -5.8412e-02, 1.9302e-02, -3.5779e-03, 3.4131e-04, -1.3129e-05),
    13: (-9.3688, -8.4873e-02, 4.2568e-02, -1.767e-02, 4.6269e-03, -7.1008e-04, 5.8214e-05, -1.9588e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195030B2/embodiment-7")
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
