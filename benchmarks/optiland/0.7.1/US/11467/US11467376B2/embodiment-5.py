"""US11467376B2/embodiment-5: telephoto lens, 3 elements, 28.19 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.19 / 3.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.823, 1.718, (1.835, 42.7)),  # 1
    (24.292, 0.093, None),
    (16.164, 0.7, (1.847, 23.8)),
    (7.483, 1.901, None),
    (-6.6, 0.839, (1.545, 56.1)),  # 5
    (-5.984, -1.0, None),
    (INF, 6.0, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.559, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, -9.3986e-04, -2.5248e-04, 9.7614e-05, -1.7943e-05, 1.9005e-06, -1.0519e-07, 2.3665e-09),
    6: (0.0, -3.1678e-04, -2.1229e-04, 7.8652e-05, -1.3553e-05, 1.3451e-06, -6.9883e-08, 1.4798e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-5")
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
