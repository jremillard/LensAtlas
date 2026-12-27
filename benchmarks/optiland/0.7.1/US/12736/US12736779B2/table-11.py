"""US12736779B2/table-11: miniature camera lens, 8 elements, 6.231 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.231 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 0.8, (1.7725, 49.62)),  # 1
    (4.317, 2.903, None),
    (-802.372, 3.0, (1.6561, 21.24)),
    (-11.376, -0.234, None),
    (INF, 1.446, None),  # 5: stop
    (22.273, 3.0, (1.7421, 49.25)),
    (-7.372, 0.5, None),
    (-11.534, 1.01, (1.6561, 21.24)),
    (16.572, 0.103, None),
    (100.0, 3.0, (1.5365, 56.5)),  # 10
    (-7.206, 0.105, None),
    (9.482, 1.536, (1.6561, 21.24)),
    (4.939, 0.793, None),
    (29.726, 2.925, (1.5365, 56.5)),
    (-10.189, 0.139, None),  # 15
    (52.655, 3.0, (1.5365, 56.5)),
    (30.592, 0.8, None),
    (INF, 0.9, (1.5168, 64.17)),
    (INF, 2.9, None),
    (INF, 0.847, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.252e-05, -1.403e-05, 1.828e-06, -4.426e-08),
    4: (0.0, 7.289e-05, -1.41e-05, 1.82e-06, -6.845e-08),
    6: (0.0, -3.556e-04, 1.563e-05, -8.294e-08, -6.856e-10),
    7: (0.0, 1.31e-03, -8.12e-05, 3.291e-06, -4.124e-08),
    8: (0.0, 1.037e-03, -1.184e-04, 5.996e-06, -1.127e-07),
    9: (0.0, 5.55e-04, -1.132e-05, 2.727e-07, -2.295e-08),
    10: (0.0, 4.008e-03, -1.155e-04, 1.231e-06, 1.676e-08),
    11: (0.0, 3.27e-03, -1.13e-04, 3.627e-06, -3.107e-08),
    12: (0.0, -4.081e-03, 1.417e-04, 3.883e-07, -8.635e-08),
    13: (0.0, -6.718e-03, 3.487e-04, -1.491e-05, 5.784e-07),
    14: (0.0, 2.009e-03, -1.31e-04, 7.935e-06, -2.08e-07),
    15: (0.0, 2.177e-03, -5.898e-05, 3.791e-06, -1.061e-07),
    16: (0.0, 1.531e-04, -3.789e-05, 3.093e-06, -8.165e-08),
    17: (0.0, -1.412e-03, 2.123e-05, -4.607e-07, -2.773e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736779B2/table-11")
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
