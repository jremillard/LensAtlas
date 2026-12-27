"""US9759892B2/embodiment-5: wide-angle lens, 6 elements, 3.62 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.62 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.855, 0.6, (1.589, 61.3)),  # 1
    (2.903, 2.601, None),
    (-13.624, 3.2, (1.639, 23.5)),
    (-8.42, 1.492, None),
    (-4.089, 1.225, (1.535, 55.7)),  # 5
    (-3.793, -0.401, None),
    (INF, 2.735, None),  # 7: stop
    (12.725, 3.46, (1.729, 54.5)),
    (-3.484, 0.01, (1.514, 38.8)),
    (-3.483, 0.5, (1.847, 23.8)),  # 10
    (-7.064, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 4.672, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-62.449, -4.2179e-03, 3.818e-04, -4.2989e-05, 1.7348e-06),
    4: (-7.4314, -1.4953e-03, 1.7438e-04, -2.7044e-05, 4.4527e-06),
    5: (1.4001, 8.0699e-03, 5.3549e-04, 5.8715e-05, 1.2763e-05),
    6: (1.1118, 6.9977e-03, 5.0724e-04, 1.6698e-06, 1.8212e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-5")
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
