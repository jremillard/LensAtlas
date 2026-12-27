"""US10502933B2/embodiment-2: miniature camera lens, 7 elements, 3.433 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.433 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.6166335, 1.158, (2.001, 29.13)),  # 1
    (6.721839156, 11.781, None),
    (-17.27020661, 19.386, (2.002, 19.32)),
    (-21.48152365, 15.082, None),
    (INF, 0.472, None),  # 5: stop
    (10.98236675, 6.16, (1.517, 64.2)),
    (-10.19189014, 2.627, None),
    (-18.77575846, 0.733, (2.002, 19.32)),
    (10.88272273, 0.277, None),
    (9.669827151, 3.254, (1.517, 64.2)),  # 10
    (-46.01833307, 0.244, None),
    (12.63882227, 3.896, (1.731, 40.5)),
    (-12.99962017, 0.127, None),
    (-18.60672136, 2.687, (1.821, 24.06)),
    (43.0554211, 2.324, None),  # 15
    (INF, 1.4, (1.517, 64.2)),
    (INF, 0.668, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.286298, 0.0, 0.0, 0.0, 0.0),
    2: (-0.5742797, 0.0, 0.0, 0.0, 0.0),
    3: (-0.02137095, -1.08188e-05, -3.335007e-08, 2.234052e-09, -1.543543e-12),
    4: (0.001961982, 1.343369e-05, 1.302784e-07, -8.624401e-10, 7.273375e-12),
    6: (0.01182412, -1.160078e-04, -1.240242e-05, 3.758659e-07, -1.32297e-08),
    7: (-0.009836431, 1.918672e-04, -1.036921e-05, 8.571783e-08, -1.968699e-09),
    8: (0.0, -3.104472e-04, -2.218569e-06, 5.682569e-07, -2.769705e-09),
    9: (0.0, -7.856332e-04, 1.57607e-05, -3.569113e-08, 6.602437e-09),
    10: (0.0, -7.981293e-04, 2.202758e-05, -1.328514e-07, 3.99682e-10),
    11: (0.0, 3.858082e-04, -5.793615e-06, 3.062593e-07, -2.446035e-09),
    12: (0.0, 2.579404e-04, -2.566156e-06, 7.508047e-08, -1.200773e-09),
    13: (0.0, 1.354636e-03, -1.456878e-05, 4.049443e-08, -3.324346e-09),
    14: (0.0, 1.469066e-03, -3.820589e-05, 3.146218e-07, -3.893071e-09),
    15: (0.0, 9.380311e-04, -2.97211e-05, 1.60091e-07, -3.976035e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502933B2/embodiment-2")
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
