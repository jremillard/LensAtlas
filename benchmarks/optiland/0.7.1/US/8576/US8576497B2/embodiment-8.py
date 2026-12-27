"""US8576497B2/embodiment-8: miniature camera lens, 5 elements, 5.2 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.2 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.4988, 0.6, (1.544, 55.9)),  # 1
    (1.6354, 1.735, None),
    (-10.9456, 2.538, (1.544, 55.9)),
    (-4.3791, -0.33, None),
    (INF, 0.395, None),  # 5: stop
    (5.6452, 2.9, (1.62, 60.3)),
    (-5.6452, 0.075, None),
    (9.1765, 0.35, (1.634, 23.8)),
    (2.77649, 0.349, None),
    (-8.1301, 0.5, (1.544, 55.9)),  # 10
    (-3.8709, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.761, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.432769, 4.09442e-03, -1.31191e-03, -5.04974e-05, 6.66588e-06, 0.0, 0.0),
    2: (-0.793326, 2.49632e-02, -8.31598e-05, 5.7054e-04, -2.00381e-04, 0.0, 0.0),
    3: (0.0, 2.28987e-03, -4.6477e-04, 2.26941e-04, -2.45436e-05, 0.0, 0.0),
    4: (0.211817, -1.19943e-03, 1.30638e-04, -1.00731e-04, 1.45915e-05, 0.0, 0.0),
    8: (-98.7128, -4.24832e-02, 9.30378e-03, -6.74998e-04, 1.45564e-05, -1.59581e-06, -4.17424e-07),
    9: (-8.26094, -1.45182e-02, 2.19009e-03, 8.32903e-04, -1.30953e-04, 0.0, 0.0),
    10: (-1.0, 3.04593e-02, 3.42066e-03, -4.65711e-04, -1.30412e-05, 0.0, 0.0),
    11: (-13.3772, -2.46887e-03, 1.42101e-02, -1.82695e-03, 4.31924e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576497B2/embodiment-8")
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
