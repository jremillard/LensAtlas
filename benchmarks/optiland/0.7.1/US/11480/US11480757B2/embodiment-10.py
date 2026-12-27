"""US11480757B2/embodiment-10: telephoto lens, 3 elements, 29.02 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 29.02 / 3.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.703, 2.278, (1.714, 38.9)),  # 1
    (-34.481, 0.02, None),
    (-128.847, 0.602, (1.728, 28.3)),
    (6.178, 1.45, None),
    (-10.879, 0.9, (1.691, 54.9)),  # 5
    (-9.071, -0.316, None),
    (INF, 5.0, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.145, (1.517, 64.2)),  # 10
    (INF, 9.953, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.19859, -1.5354e-04, 3.8293e-06, -1.771e-06, 2.4117e-07, -1.5391e-08, 4.0608e-10, 0.0),
    2: (0.0, 3.2337e-04, 5.8236e-06, -3.6193e-06, 7.4901e-07, -7.3748e-08, 3.5986e-09, -6.6155e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-10")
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
