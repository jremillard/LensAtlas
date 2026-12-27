"""US11675166B2/embodiment-7: miniature camera lens, 8 elements, 6.37 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2543, None),  # 1: stop
    (3.5885, 0.5766, (1.546, 56.11)),
    (3.7097, 0.1423, None),
    (3.5422, 1.1152, (1.546, 56.11)),
    (-16.4936, 0.03, None),  # 5
    (4.2435, 0.32, (1.666, 20.4)),
    (2.4854, 0.7964, None),
    (72.876, 0.5832, (1.546, 56.11)),
    (-14.4974, 0.3863, None),
    (-2.8416, 0.35, (1.678, 19.25)),  # 10
    (-3.772, 0.03, None),
    (24.6761, 0.45, (1.57, 37.32)),
    (-20.3548, 0.03, None),
    (2.2684, 0.48, (1.546, 56.11)),
    (2.715, 1.0961, None),  # 15
    (3.415, 0.48, (1.536, 55.74)),
    (1.9044, 0.7282, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3933, -1.0577e-02, -5.9466e-04, -1.9603e-03, 1.7982e-03, -1.0673e-03, 3.6965e-04, -7.1537e-05, 7.2797e-06, -3.0591e-07),
    3: (-0.1356, -2.9817e-02, -6.3798e-03, -2.8189e-04, 2.348e-03, -1.0184e-03, 2.1209e-04, -2.3988e-05, 1.3858e-06, -3.0951e-08),
    4: (0.2009, -1.3875e-02, -5.2825e-03, -5.2917e-04, 1.8517e-03, -3.6648e-04, -7.3692e-05, 3.5679e-05, -4.7402e-06, 2.1814e-07),
    5: (-24.7367, 1.6151e-02, -1.2661e-02, 3.1835e-03, 8.2261e-04, -8.7756e-04, 2.8204e-04, -4.5914e-05, 3.8333e-06, -1.3246e-07),
    6: (0.6862, -3.3715e-02, 1.0415e-02, -1.2139e-02, 1.0299e-02, -5.3205e-03, 1.6644e-03, -3.0865e-04, 3.158e-05, -1.393e-06),
    7: (-0.0145, -5.1269e-02, 2.5198e-02, -1.979e-02, 1.3302e-02, -6.4963e-03, 2.1207e-03, -4.3633e-04, 5.1456e-05, -2.661e-06),
    8: (-99.0, -8.2667e-03, -4.635e-03, 6.8609e-03, -7.3832e-03, 4.9955e-03, -2.1932e-03, 5.9638e-04, -9.1985e-05, 6.1618e-06),
    9: (30.8498, -3.5869e-03, -1.4957e-02, 1.4087e-02, -1.0056e-02, 4.9832e-03, -1.6408e-03, 3.4329e-04, -4.1545e-05, 2.2191e-06),
    10: (-0.8574, 4.6207e-02, -4.4161e-02, 3.1195e-02, -1.4385e-02, 4.4275e-03, -8.8134e-04, 1.0821e-04, -7.4278e-06, 2.1642e-07),
    11: (0.3449, 2.3145e-02, -2.5629e-02, 1.8376e-02, -7.9339e-03, 2.2598e-03, -4.3124e-04, 5.3506e-05, -3.8794e-06, 1.2313e-07),
    12: (-99.0, 6.0782e-03, -9.8176e-04, -9.9341e-04, 5.3485e-04, -2.1461e-04, 5.7694e-05, -9.3273e-06, 8.1102e-07, -2.8763e-08),
    13: (27.8334, -7.1508e-03, 8.0259e-03, -4.3681e-03, 1.2398e-03, -2.3409e-04, 3.2776e-05, -3.2105e-06, 1.8749e-07, -4.7736e-09),
    14: (-4.0103, 3.18e-03, -4.2907e-03, -9.9983e-05, -1.0038e-04, 6.9943e-05, -1.2205e-05, 9.5279e-07, -3.2995e-08, 3.4433e-10),
    15: (-3.3514, 1.3618e-02, -5.6307e-03, -8.2822e-04, 5.9403e-04, -1.2081e-04, 1.3249e-05, -8.443e-07, 2.9407e-08, -4.3245e-10),
    16: (-18.5957, -6.2633e-02, 1.0618e-02, -5.4593e-04, -6.2787e-05, 1.3243e-05, -1.0639e-06, 4.5347e-08, -9.8575e-10, 8.2651e-12),
    17: (-5.6888, -4.4806e-02, 1.0219e-02, -1.873e-03, 2.5221e-04, -2.5269e-05, 1.8548e-06, -9.0554e-08, 2.5279e-09, -2.9986e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11675166B2/embodiment-7")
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
