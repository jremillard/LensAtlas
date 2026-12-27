"""US11125978B2/embodiment-6: wide-angle lens, 7 elements, 4.37 mm, f/1.84. Optiland 0.7.1.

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
    (-17.481, 0.031, None),
    (2.328, 0.713, (1.544, 56)),
    (-6.171, 0.446, None),
    (2.45, 0.551, (1.534, 55.9)),  # 15
    (1.134, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.376, None),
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
    13: (-11.701, 3.828e-02, -1.5901e-02, -1.5116e-03, 1.5045e-03, -3.341e-04, 3.7748e-05, -2.1907e-06, 5.1354e-08, 8.1427e-14),
    14: (-11.198, 1.7963e-01, -9.7538e-02, 2.9245e-02, -5.9894e-03, 8.497e-04, -8.046e-05, 4.797e-06, -1.6211e-07, 2.3649e-09),
    15: (-1.0226, -1.2023e-01, 1.9363e-02, -1.2025e-03, 1.033e-05, -1.0927e-06, 5.6537e-07, -5.0377e-08, 1.8356e-09, -2.4996e-11),
    16: (-3.1217, -7.0959e-02, 2.2024e-02, -5.2545e-03, 8.7566e-04, -9.5824e-05, 6.672e-06, -2.8398e-07, 6.7365e-09, -6.8265e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-6")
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
