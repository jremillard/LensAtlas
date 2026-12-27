"""US11480757B2/embodiment-6: telephoto lens, 3 elements, 28.15 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.15 / 3.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.324, 1.596, (1.566, 37.4)),  # 1
    (-183.194, 0.05, None),
    (9.342, 1.341, (1.614, 26)),
    (3.724, 1.239, None),
    (121.31, 0.997, (1.804, 46.6)),  # 5
    (-19.961, -0.293, None),
    (INF, 5.343, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13564, 4.5994e-04, -1.5359e-04, 3.1068e-05, -3.6329e-06, 2.4551e-07, -9.1047e-09, 1.3982e-10),
    2: (0.0, -2.6639e-03, 7.5882e-04, -7.741e-05, 3.747e-06, -4.7394e-08, -3.12e-09, 1.0018e-10),
    3: (0.0, -7.5803e-03, 1.1295e-03, -1.0125e-04, 4.6834e-06, -5.8517e-08, -3.3361e-09, 1.055e-10),
    4: (-0.60035, -6.6997e-03, 4.7724e-04, -1.9961e-05, -1.5069e-06, 2.5552e-07, -1.3376e-08, 2.5309e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-6")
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
