"""US12481131B2/embodiment-5: wide-angle lens, 9 elements, 4.26 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.26 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.66, 1.0, (1.772, 49.6)),  # 1
    (4.38, 2.32, None),
    (16.23, 1.36, (1.923, 18.9)),
    (INF, 2.02, None),
    (-5.22, 2.6, (1.729, 54.7)),  # 5
    (-6.4, -0.43, None),
    (INF, 0.53, None),  # 7: stop
    (10.63, 3.28, (1.717, 47.9)),
    (-4.4, 0.005, (1.514, 38.8)),
    (-4.4, 0.6, (1.762, 26.5)),  # 10
    (-312.5, 0.1, None),
    (7.32, 2.49, (1.618, 63.3)),
    (-30.98, 1.04, None),
    (INF, -0.07, None),
    (34.9, 2.17, (1.693, 53.2)),  # 15
    (-10.87, 0.74, None),
    (-5.92, 0.6, (1.834, 37.2)),
    (-43.05, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.159, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (90.0, -1.0196457e-03, 5.5871266e-05, -4.9770573e-06, 6.0764476e-07, -3.0002586e-08),
    16: (-7.27315, 2.2668913e-04, 3.564024e-06, 1.0049049e-05, -2.6740656e-07, 4.4728845e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-5")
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
