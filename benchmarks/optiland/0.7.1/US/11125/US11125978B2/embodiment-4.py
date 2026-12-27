"""US11125978B2/embodiment-4: wide-angle lens, 7 elements, 4.37 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.37 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.403, 0.327, (1.545, 56.1)),  # 1
    (-4.564, 0.03, None),
    (2.134, 0.547, (1.544, 56)),
    (3.451, 0.167, None),
    (INF, 0.269, None),  # 5: stop
    (27.483, 0.741, (1.545, 56.1)),
    (-4.138, -0.368, None),
    (INF, 0.659, None),
    (-3.421, 0.38, (1.669, 19.4)),
    (-7.719, 0.363, None),  # 10
    (-3.712, 0.565, (1.566, 37.4)),
    (-17.481, 0.03, None),
    (2.325, 0.722, (1.544, 56)),
    (-5.982, 0.449, None),
    (2.542, 0.548, (1.534, 55.9)),  # 15
    (1.146, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-43.472, 6.2859e-03, 6.6979e-03, -2.5008e-03, 6.0267e-04, -5.5874e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-59.347, -2.3508e-03, 2.1778e-02, -1.0305e-02, 2.9771e-03, -3.0262e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.93571, -1.0308e-02, 5.405e-03, 1.7057e-03, -1.0833e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.1877, -4.8113e-02, 1.694e-02, -1.1513e-02, 2.3899e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.5281e-02, -3.4735e-03, -1.4926e-02, 1.1137e-02, -5.9698e-03, 0.0, 0.0, 0.0, 0.0),
    7: (0.10405, -5.307e-02, -1.4149e-02, 7.0326e-03, -1.371e-03, -1.0789e-03, 0.0, 0.0, 0.0, 0.0),
    9: (3.6614, -6.894e-02, -4.5949e-02, 6.1436e-02, -2.3584e-02, 1.8e-03, 8.937e-04, 0.0, 0.0, 0.0),
    10: (0.64162, -9.7034e-03, -3.9932e-02, 3.1208e-02, -1.1211e-02, 1.6063e-03, 1.0838e-05, 0.0, 0.0, 0.0),
    11: (-30.861, 3.4401e-03, 3.8682e-02, -5.6039e-02, 3.5454e-02, -1.2695e-02, 2.6028e-03, -2.7991e-04, 1.2058e-05, 0.0),
    12: (0.0, -1.3967e-01, 9.786e-02, -4.9396e-02, 1.6985e-02, -3.5825e-03, 4.4527e-04, -3.0169e-05, 8.6178e-07, 0.0),
    13: (-12.259, 3.753e-02, -1.6368e-02, -8.7281e-04, 1.373e-03, -3.5097e-04, 4.7543e-05, -3.6402e-06, 1.4649e-07, -2.3948e-09),
    14: (-1.5241, 1.7636e-01, -9.2704e-02, 2.7388e-02, -5.5326e-03, 7.6807e-04, -7.0322e-05, 4.0072e-06, -1.282e-07, 1.7574e-09),
    15: (-1.0, -1.2534e-01, 2.2475e-02, -2.1563e-03, 1.7945e-04, -1.8923e-05, 1.6924e-06, -9.1746e-08, 2.6253e-09, -3.0664e-11),
    16: (-3.2686, -6.9041e-02, 2.0771e-02, -4.7359e-03, 7.5532e-04, -7.9125e-05, 5.2512e-06, -2.1154e-07, 4.7122e-09, -4.4496e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-4")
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
