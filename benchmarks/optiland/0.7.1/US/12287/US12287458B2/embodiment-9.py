"""US12287458B2/embodiment-9: telephoto lens, 6 elements, 26.15 mm, f/3.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 26.15 / 3.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.417, 2.35, (1.697, 55.5)),  # 1
    (13.374, 0.464, None),
    (INF, -0.24, None),  # 3: stop
    (7.148, 1.35, (1.614, 25.6)),
    (4.24, 0.253, None),  # 5
    (6.651, 1.35, (1.544, 56)),
    (141.091, 0.05, None),
    (8.149, 0.997, (1.639, 23.5)),
    (4.635, 0.858, None),
    (INF, 0.65, None),  # 10
    (-6.33, 0.861, (1.669, 19.5)),
    (-4.886, 0.708, None),
    (-17.802, 0.903, (1.639, 23.5)),
    (-32.941, 13.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 2.19, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.5605e-03, -2.4263e-05, 5.3735e-06, -3.9176e-07, 9.4156e-09, 0.0),
    5: (-0.99342, -3.3089e-04, -5.9588e-04, 1.256e-04, -1.2137e-05, 5.4092e-07, -9.3017e-09),
    6: (0.0, 1.7106e-03, -7.2354e-04, 1.7685e-04, -2.0905e-05, 1.2687e-06, -3.0615e-08),
    7: (0.0, 1.2627e-03, 2.5584e-04, -5.8162e-05, 4.0306e-06, 1.3471e-07, -1.6326e-08),
    8: (0.0, -6.9699e-04, 2.2764e-04, -1.0188e-04, 1.6526e-05, -1.104e-06, 2.3267e-08),
    9: (0.0, 9.3749e-05, -5.2125e-04, 6.6397e-05, -2.6089e-06, -9.6783e-08, 0.0),
    11: (0.0, 6.2685e-03, -1.4779e-03, 2.0047e-04, -1.9009e-05, 7.5588e-07, 0.0),
    12: (-6.8443, -5.8031e-04, -8.0836e-04, 1.433e-04, -1.4427e-05, 5.88e-07, 0.0),
    13: (0.0, -4.5096e-04, -8.8262e-04, 2.0211e-04, -2.7243e-05, 1.8713e-06, -5.6859e-08),
    14: (0.0, -2.9373e-03, -5.6276e-05, 2.8111e-05, -4.648e-06, 2.9551e-07, -7.8531e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-9")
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
