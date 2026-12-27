"""US12078787B2/embodiment-4: telephoto lens, 5 elements, 19.24 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 19.24 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.868, None),  # 1: stop
    (6.411, 1.056, (1.545, 56.1)),
    (160.181, 0.08, None),
    (13.949, 0.814, (1.544, 56)),
    (219.007, 0.498, None),  # 5
    (14.425, 1.4, (1.639, 23.5)),
    (3.845, 1.781, None),
    (-3.394, 1.143, (1.544, 56)),
    (-3.554, 0.1, None),
    (16.417, 0.428, (1.66, 20.4)),  # 10
    (27.684, 11.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.183, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4153, -1.4188e-04, 8.5933e-05, -2.0634e-05, 2.7273e-06, -1.8222e-07, 5.6955e-09),
    3: (-2.8651, -4.8871e-04, -9.8867e-05, 5.1372e-05, -6.9734e-06, 4.2198e-07, -9.7872e-09),
    4: (-2.3291, 5.6722e-04, -4.1412e-04, 1.305e-04, -1.7419e-05, 1.0609e-06, -2.7333e-08),
    5: (-73.077, -3.1324e-04, 3.2941e-04, -7.2856e-05, 5.8973e-06, -1.8552e-07, -9.0669e-11),
    6: (-47.38, -2.9024e-03, 1.1734e-03, -3.2328e-04, 4.2856e-05, -2.6429e-06, 6.281e-08),
    7: (-0.65037, -5.053e-03, 1.656e-03, -5.2122e-04, 8.2463e-05, -5.7864e-06, 1.5143e-07),
    8: (-0.037084, 6.2634e-03, 6.3183e-04, -2.9604e-04, 6.0724e-05, -5.1203e-06, 1.6424e-07),
    9: (-2.4486, 5.674e-04, 1.5827e-04, -7.8562e-05, 1.811e-05, -1.674e-06, 5.1814e-08),
    10: (20.05, -8.1147e-03, 9.4797e-04, -2.2005e-05, -8.1191e-06, 8.6222e-07, -3.0132e-08),
    11: (-10.063, -9.9879e-03, 1.4485e-03, -1.2179e-04, 5.1039e-06, -2.1381e-08, -4.9797e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-4")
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
