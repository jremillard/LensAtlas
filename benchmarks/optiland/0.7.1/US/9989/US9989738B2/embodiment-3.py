"""US9989738B2/embodiment-3: camera lens, 7 elements, 3.933 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.933 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.72542112, 3.248, (1.538, 74.7)),  # 1
    (11.09386061, 7.792, None),
    (-36.41795267, 2.608, (1.497, 81.61)),
    (8.152586549, 4.084, None),
    (39.08120777, 20.666, (1.565, 54.5)),  # 5
    (-12.49157985, -1.085, None),
    (INF, 1.135, None),  # 7: stop
    (9.881138916, 5.984, (1.497, 81.61)),
    (-22.22607853, 1.892, None),
    (-40.39950104, 1.167, (1.65, 21.4)),  # 10
    (7.438588845, 2.031, None),
    (7.403619782, 6.812, (1.565, 58)),
    (-5.358437812, 0.05, None),
    (11.32410894, 1.429, (1.65, 21.4)),
    (4.618366579, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (23.44729, -2.429652e-06, 5.570891e-07, -8.455942e-09, 2.438559e-10),
    6: (-2.811012, -3.151645e-05, 3.523769e-07, -8.996938e-09, 2.326271e-10),
    10: (35.08533, -1.667514e-04, -1.080818e-05, 1.91637e-07, -5.605934e-10),
    11: (-0.6554327, -6.451405e-04, 3.180283e-06, -1.505505e-07, 2.233307e-09),
    12: (-3.142623, 3.380216e-04, -3.198528e-06, 9.756499e-08, -8.896257e-10),
    13: (-5.347068, -4.612147e-05, 5.027654e-07, 2.120209e-07, -4.012372e-09),
    14: (-37.52623, -9.003988e-04, -1.791377e-05, 1.012513e-06, -3.585733e-08),
    15: (-5.927011, -1.610314e-03, -8.335252e-06, 1.747801e-07, -2.045902e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989738B2/embodiment-3")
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
