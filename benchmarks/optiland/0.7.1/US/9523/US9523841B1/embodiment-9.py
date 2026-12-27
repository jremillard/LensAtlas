"""US9523841B1/embodiment-9: miniature camera lens, 8 elements, 5.16 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.16 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.48, None),  # 1: stop
    (2.365, 0.592, (1.53, 55.8)),
    (2.218, 0.05, None),
    (2.164, 0.5, (1.544, 55.9)),
    (-104.892, 0.05, None),  # 5
    (9.517, 0.35, (1.639, 23.5)),
    (2.883, 0.438, None),
    (10.935, 0.587, (1.544, 55.9)),
    (13.582, 0.077, None),
    (101.913, 0.6, (1.544, 55.9)),  # 10
    (17.202, 0.3, None),
    (5.371, 0.635, (1.544, 55.9)),
    (-4.027, 0.09, None),
    (INF, 0.51, (1.639, 23.5)),
    (9.532, 0.368, None),  # 15
    (2.742, 0.5, (1.544, 55.9)),
    (1.424, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.61633, 4.1471e-03, 1.3823e-02, -2.7045e-02, 3.7565e-02, -2.8085e-02, 1.0875e-02, -1.7349e-03),
    3: (-4.6935, -3.7944e-02, -5.2898e-03, 1.2647e-02, -1.6575e-03, -2.5743e-03, -4.3887e-04, 4.3328e-04),
    4: (-0.16696, -9.6723e-02, -1.0946e-02, 1.5466e-02, -8.1248e-04, -2.8312e-03, 1.5711e-04, 3.6681e-04),
    5: (-1.0, -3.5264e-02, 3.9482e-02, -3.3636e-02, 1.7693e-02, -5.538e-03, 1.5632e-03, -5.5765e-05),
    6: (-50.0, -4.0153e-02, 6.8981e-02, -5.4246e-02, 1.2851e-02, 4.2199e-03, -2.9487e-03, 3.9469e-04),
    7: (-3.6749, -9.3531e-03, 3.4304e-02, -3.7266e-02, 2.111e-02, -6.7535e-03, 1.2829e-03, -1.4186e-04),
    8: (2.5558, -1.8886e-02, -4.1268e-03, 5.8229e-04, -4.2897e-03, 8.4564e-04, 1.4836e-03, -4.204e-04),
    9: (-40.832, -7.2596e-02, 2.6352e-02, -1.8597e-03, -6.8013e-03, 5.4807e-03, -2.0808e-03, 3.1025e-04),
    10: (-50.0, -1.1236e-01, 4.4805e-02, 5.1484e-03, 3.1831e-04, -4.5513e-03, 1.716e-03, -1.998e-04),
    11: (-20.0, -6.8599e-02, -4.3923e-02, 6.1911e-02, -3.1864e-02, 9.608e-03, -1.6484e-03, 1.1898e-04),
    12: (5.5981, 3.9586e-02, -6.5741e-02, 3.0873e-02, -1.1553e-02, 3.287e-03, -6.072e-04, 4.7269e-05),
    13: (-8.7463, 7.3517e-02, -3.4583e-02, -4.3841e-03, 6.3986e-03, -1.8407e-03, 2.3833e-04, -1.2123e-05),
    14: (0.0, -4.4898e-03, -4.7834e-02, 3.2977e-02, -1.1111e-02, 2.1352e-03, -2.2329e-04, 9.6511e-06),
    15: (-14.392, -3.4323e-02, -1.9783e-02, 1.5191e-02, -4.3713e-03, 6.6283e-04, -5.2582e-05, 1.7195e-06),
    16: (-20.0, -8.1983e-02, -2.1184e-02, 1.572e-02, -3.2459e-03, 3.2905e-04, -1.6885e-05, 3.5196e-07),
    17: (-4.2848, -7.4151e-02, 1.9138e-02, -3.4425e-03, 4.331e-04, -3.5604e-05, 1.6618e-06, -3.278e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-9")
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
