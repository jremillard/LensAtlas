"""US10571661B2/embodiment-8: miniature camera lens, 8 elements, 3.81 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.81 / 1.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.92, 0.182, (1.669, 19.5)),  # 1
    (1.765, 0.03, None),
    (1.857, 0.573, (1.545, 56)),
    (4.432, 0.037, None),
    (INF, 0.003, None),  # 5: stop
    (3.264, 0.23, (1.669, 19.5)),
    (2.497, 0.184, None),
    (2.42, 0.437, (1.544, 56)),
    (7.865, -0.04, None),
    (INF, 0.359, None),  # 10
    (-18.28, 0.317, (1.669, 19.5)),
    (9.931, 0.119, None),
    (-4.234, 0.45, (1.544, 56)),
    (-1.543, 0.025, None),
    (12.076, 0.387, (1.669, 19.5)),  # 15
    (-140.349, 0.278, None),
    (2.433, 0.312, (1.544, 56)),
    (1.005, 0.4, None),
    (INF, 0.21, (1.544, 56)),
    (INF, 0.562, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.43103, -1.5135e-02, 2.3019e-02, -5.3485e-02, 4.7621e-02, -2.3235e-02, 4.009e-03, 0.0, 0.0, 0.0),
    2: (-0.27695, -5.5586e-03, -2.7074e-02, 2.9887e-03, 3.8215e-03, -2.9578e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-0.38667, 1.01e-02, -4.6149e-02, 3.9482e-02, -2.8954e-02, 8.113e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-3.9922, -5.8373e-02, -6.8163e-02, 8.4238e-02, -4.4092e-02, 1.037e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-37.464, 1.2402e-02, -2.0369e-01, 3.6361e-01, -3.2601e-01, 1.6581e-01, -3.5221e-02, 0.0, 0.0, 0.0),
    7: (-18.452, 4.5875e-03, -7.731e-02, 7.4956e-02, 3.6871e-02, -8.9116e-02, 3.9998e-02, 0.0, 0.0, 0.0),
    8: (-16.655, 5.9142e-02, -1.5637e-01, 1.2277e-01, -9.9744e-02, 3.2886e-02, 3.991e-03, 0.0, 0.0, 0.0),
    9: (-6.8319, -2.4568e-02, -6.4073e-02, 7.0349e-03, -2.7123e-02, 2.2785e-02, -5.5447e-03, 0.0, 0.0, 0.0),
    11: (90.0, -2.6154e-01, 3.881e-01, -9.6169e-01, 1.2886e+00, -8.7024e-01, 2.6495e-01, -2.3335e-02, 0.0, 0.0),
    12: (54.464, -3.4711e-01, 9.4391e-01, -2.0257e+00, 2.2809e+00, -1.3711e+00, 4.1305e-01, -4.8437e-02, 0.0, 0.0),
    13: (8.8723, -2.0588e-01, 1.3092e+00, -2.704e+00, 2.8482e+00, -1.6385e+00, 4.8642e-01, -5.8327e-02, 0.0, 0.0),
    14: (-1.1897, 1.4705e-01, -2.6104e-01, 3.3022e-01, -2.6879e-01, 1.2969e-01, -3.2261e-02, 3.1158e-03, 0.0, 0.0),
    15: (3.0182, 2.3205e-01, -6.2269e-01, 7.3081e-01, -5.9375e-01, 3.2198e-01, -1.1327e-01, 2.3364e-02, -2.094e-03, 0.0),
    16: (-2.3943, 9.0345e-02, -2.0024e-01, 1.477e-01, -7.0409e-02, 2.054e-02, -3.1943e-03, 2.0101e-04, 0.0, 0.0),
    17: (-22.655, -4.9378e-01, 4.5553e-01, -3.0082e-01, 1.3859e-01, -4.0662e-02, 7.0126e-03, -6.1286e-04, 1.4712e-05, 7.3927e-07),
    18: (-6.0624, -2.6178e-01, 2.3749e-01, -1.4793e-01, 6.2715e-02, -1.7982e-02, 3.3976e-03, -4.0235e-04, 2.6832e-05, -7.6057e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-8")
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
