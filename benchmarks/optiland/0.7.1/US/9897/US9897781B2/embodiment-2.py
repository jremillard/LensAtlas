"""US9897781B2/embodiment-2: miniature camera lens, 7 elements, 3.414 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.414 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.9002006, 2.232, (1.702, 41.15)),  # 1
    (11.21619303, 8.412, None),
    (-19.78663237, 2.839, (1.565, 58)),
    (7.24880106, 3.004, None),
    (20.58356249, 18.449, (1.632, 23.4)),  # 5
    (-12.69617188, 0.0, None),
    (INF, 1.294, None),  # 7: stop
    (13.39049993, 4.704, (1.565, 58)),
    (-13.5170821, 0.376, None),
    (-15.81362596, 1.768, (1.65, 21.4)),  # 10
    (6.9135128, 0.13, None),
    (7.867846724, 3.179, (1.565, 58)),
    (86.46043888, 3.749, None),
    (6.85134818, 8.02, (1.565, 58)),
    (201.0326562, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.933912, 1.123483e-04, -1.392673e-07, 4.513229e-09, 4.335088e-11, -1.069253e-12, 5.654648e-15),
    4: (-0.3858963, -4.53738e-04, 1.29477e-06, 2.016883e-08, 7.336173e-11, -7.304525e-13, 1.238495e-14),
    5: (5.117383, -2.862699e-04, -2.372119e-07, -5.74918e-09, 4.06336e-10, 1.667472e-12, -1.040735e-14),
    6: (-2.299742, -8.991623e-06, 4.848725e-07, 1.321003e-08, -4.402492e-10, 8.930301e-12, 4.560165e-14),
    8: (-0.5136786, -2.950156e-05, 1.869698e-07, 3.858575e-08, -1.409052e-09, -8.644341e-14, -7.625573e-16),
    9: (-0.5964997, -4.07381e-05, -1.026079e-06, -1.470663e-08, 4.60102e-10, -3.732226e-12, 2.832806e-17),
    10: (0.07753137, 7.616772e-05, -3.993908e-06, 3.248841e-09, 1.510128e-09, 5.332691e-12, -2.680473e-16),
    11: (-1.284751, -1.285736e-05, -8.637112e-07, -3.422349e-08, 9.468955e-10, -1.738647e-13, -4.04463e-16),
    12: (-0.4972141, -3.91594e-05, -1.059939e-06, 5.383333e-10, -2.410515e-10, 2.232937e-11, 8.699824e-15),
    13: (44.98599, -1.890737e-04, 6.280048e-06, 2.09154e-08, 4.578987e-10, 1.180854e-11, 2.085329e-15),
    14: (-0.20729, -4.956466e-04, -7.386762e-07, 3.831124e-09, -2.872008e-09, -2.016393e-12, 2.534808e-14),
    15: (-50.0, 9.709e-04, -3.3504e-05, -9.535927e-07, 2.999885e-08, -2.592937e-17, -1.081916e-19),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9897781B2/embodiment-2")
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
