"""US10795119B2/embodiment-10: wide-angle lens, 6 elements, 2.44 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.44 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.941, 0.23, (1.544, 56)),  # 1
    (1.594, 0.55, None),
    (1.957, 0.691, (1.507, 70.5)),
    (-3.48, -0.085, None),
    (INF, 0.436, None),  # 5: stop
    (2.785, 0.23, (1.65, 21.5)),
    (2.288, 0.166, None),
    (INF, 0.67, (1.515, 56.4)),
    (2.301, 0.062, None),
    (1.521, 1.085, (1.544, 56)),  # 10
    (-1.488, 0.136, None),
    (2.636, 0.559, (1.688, 18.7)),
    (1.007, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.432, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.0, 2.5372e-01, -4.2356e-01, 5.4906e-01, -5.9061e-01, 4.6295e-01, -2.4715e-01, 8.4217e-02, -1.6406e-02, 1.3768e-03),
    2: (-7.5245, 6.0937e-01, -6.94e-01, 1.0263e+00, -1.2205e+00, 1.0353e+00, -5.2842e-01, 7.8801e-02, 9.4495e-02, -3.872e-02),
    3: (2.5392, 3.1082e-03, -1.1934e-01, 7.9039e-01, -3.7165e+00, 1.0598e+01, -1.8868e+01, 2.0519e+01, -1.251e+01, 3.3153e+00),
    4: (16.262, -5.6436e-02, 5.3622e-01, -4.6725e+00, 2.9051e+01, -1.0991e+02, 2.5898e+02, -3.6845e+02, 2.892e+02, -9.5241e+01),
    6: (-42.483, -3.6773e-02, -2.4019e-01, -5.0551e-01, 4.0844e+00, -1.2221e+01, 2.1477e+01, -2.3271e+01, 1.4482e+01, -3.9993e+00),
    7: (0.16084, -2.4783e-01, 3.7871e-01, -1.3189e+00, 2.9937e+00, -4.2776e+00, 3.9278e+00, -2.2135e+00, 6.8718e-01, -8.9471e-02),
    8: (0.0, -1.1303e-01, 3.5216e-01, -6.452e-01, 5.7423e-01, -1.4877e-01, -1.1212e-01, 9.5603e-02, -2.6694e-02, 2.6215e-03),
    9: (-23.497, -2.5187e-01, -2.7768e-02, 2.5826e-01, -5.2115e-01, 5.8938e-01, -3.9086e-01, 1.5183e-01, -3.1394e-02, 2.6182e-03),
    10: (-7.0541, -2.6338e-02, -6.059e-02, 8.8779e-02, -1.2712e-01, 9.6915e-02, -4.4346e-02, 1.3842e-02, -2.7285e-03, 2.3774e-04),
    11: (-0.44329, 3.7993e-01, -4.6712e-01, 5.764e-01, -5.3978e-01, 3.3335e-01, -1.3265e-01, 3.2851e-02, -4.5824e-03, 2.734e-04),
    12: (-2.7037, -2.4525e-02, -3.2306e-01, 3.5575e-01, -2.0228e-01, 6.6545e-02, -1.2858e-02, 1.424e-03, -8.3072e-05, 1.9672e-06),
    13: (-1.0906, -3.591e-01, 1.938e-01, -7.8001e-02, 2.2814e-02, -4.7793e-03, 6.9494e-04, -6.6275e-05, 3.7123e-06, -9.2286e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-10")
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
