"""US10197772B2/embodiment-6: camera lens, 5 elements, 5.08 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.08 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.807, 1.0, (1.603, 60.7)),  # 1
    (4.512, 5.427, None),
    (-3.27, 2.579, (1.559, 40.4)),
    (-5.447, 0.541, None),
    (INF, -0.431, None),  # 5: stop
    (7.263, 2.382, (1.603, 60.7)),
    (47.619, 2.805, None),
    (4.951, 3.549, (1.534, 55.9)),
    (-4.436, 0.089, None),
    (-6.82, 1.493, (1.671, 19.5)),  # 10
    (15.842, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.55107, 3.5461e-03, 6.6307e-05, 0.0, 0.0),
    4: (-0.67949, 1.4807e-03, 2.6607e-05, 0.0, 0.0),
    8: (-0.28242, 5.5168e-04, -4.5495e-05, 2.6782e-06, -1.8308e-07),
    9: (-5.1229, -1.1575e-04, 1.4559e-04, -1.1339e-05, 3.3665e-07),
    10: (-5.6729, -1.2436e-03, 2.9696e-04, -1.563e-05, 5.0819e-07),
    11: (-99.0, 2.2439e-03, 1.6534e-04, 1.0305e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-6")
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
