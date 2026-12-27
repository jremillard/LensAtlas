"""US10852513B2/embodiment-4: miniature camera lens, 7 elements, 4.31 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.31 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.411, None),  # 1: stop
    (1.92, 0.607, (1.518, 63.5)),
    (-86.485, 0.063, None),
    (INF, 0.18, (1.614, 26)),
    (5.254, 0.453, None),  # 5
    (-97.734, 0.622, (1.544, 56)),
    (-5.708, 0.202, None),
    (-4.338, 0.284, (1.639, 23.3)),
    (-9.959, 0.202, None),
    (-1.767, 0.241, (1.544, 56)),  # 10
    (-2.631, 0.03, None),
    (1.66, 0.693, (1.544, 56)),
    (6.659, 1.022, None),
    (-1.783, 0.197, (1.544, 56)),
    (-64.1, 0.2, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.37854, 3.3637e-03, 2.9244e-02, -4.7781e-02, 4.4771e-02, -1.6852e-02, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, 1.6722e-02, -6.0303e-03, -5.7809e-03, 5.156e-04, 1.7751e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -3.3563e-03, -6.4396e-03, 1.0771e-02, -1.0881e-02, 9.2255e-03, 0.0, 0.0, 0.0, 0.0),
    5: (16.807, -3.4658e-02, -4.463e-03, 1.4377e-03, 4.1768e-03, 1.6823e-03, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -4.6031e-02, -6.7298e-02, 9.1575e-02, -1.4928e-01, 1.1113e-01, -3.1984e-02, 0.0, 0.0, 0.0),
    7: (-5.3978, -1.5693e-02, -8.8808e-02, 5.3957e-02, -4.951e-02, 3.2644e-02, -8.3525e-03, 0.0, 0.0, 0.0),
    8: (3.6686, -8.0597e-03, -1.5824e-01, 2.3986e-01, -1.9292e-01, 8.166e-02, -1.3949e-02, 0.0, 0.0, 0.0),
    9: (10.774, 2.6076e-02, -2.5828e-01, 3.2722e-01, -1.9291e-01, 5.4346e-02, -5.6235e-03, 0.0, 0.0, 0.0),
    10: (-21.386, 1.2097e-01, -2.6319e-01, 2.5708e-01, -1.3414e-01, 3.5386e-02, -3.6807e-03, 0.0, 0.0, 0.0),
    11: (-0.32443, 4.0738e-02, 9.0586e-03, -2.2697e-02, 1.3474e-02, -3.0835e-03, 2.3356e-04, 0.0, 0.0, 0.0),
    12: (-16.878, 1.8899e-02, -3.0164e-02, 1.1155e-02, -3.3049e-03, 4.3198e-04, 1.2239e-05, -4.3028e-06, 0.0, 0.0),
    13: (-88.354, 3.4931e-02, -2.754e-02, 6.265e-03, 4.7229e-06, -5.1254e-04, 1.5073e-04, -1.8249e-05, 8.2795e-07, 0.0),
    14: (-4.9564, -8.4412e-03, -3.9133e-02, 1.7466e-02, -2.9352e-03, 1.9832e-04, 1.5767e-06, -8.4222e-07, 2.8823e-08, 0.0),
    15: (83.995, 4.0469e-02, -5.2209e-02, 2.4333e-02, -7.3795e-03, 1.5119e-03, -1.9986e-04, 1.6024e-05, -7.0179e-07, 1.2809e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-4")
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
