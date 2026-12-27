"""US10139594B2/embodiment-10: camera lens, 4 elements, 11.67 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.67 / 2.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (4.417, 2.083, (1.544, 55.9)),
    (-7.124, 0.101, None),
    (-11.236, 2.291, (1.639, 23.5)),
    (8.398, 0.337, None),  # 5
    (7.062, 1.536, (1.639, 23.3)),
    (14.459, 0.375, None),
    (-2.377, 0.43, (1.544, 55.9)),
    (-4.178, 1.218, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 3.16, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.44382, -5.0428e-03, 6.8887e-04, -1.918e-03, 1.2796e-03, -4.9902e-04, 9.7185e-05, -7.3094e-06),
    3: (4.543, -3.7025e-03, -1.6214e-03, 1.2022e-03, -2.9248e-04, 4.9006e-05, -4.3008e-06, 0.0),
    4: (13.524, 7.8445e-03, -9.7043e-04, 1.1473e-03, -9.1823e-05, -7.9944e-06, 3.2462e-07, 0.0),
    5: (-72.49, -6.3297e-03, 2.2843e-04, 5.6314e-04, 7.6268e-05, 7.1215e-05, 0.0, 0.0),
    6: (-16.787, -4.1289e-02, 3.2944e-03, -4.6385e-03, 2.7307e-03, -6.563e-04, 4.4849e-05, 0.0),
    7: (41.836, -4.1111e-02, 1.9819e-02, -5.8949e-03, 1.1371e-03, -1.2023e-04, -5.7579e-07, 0.0),
    8: (-0.16263, -1.1584e-02, 5.9866e-02, -2.8981e-02, 6.6006e-03, -3.471e-04, -9.1332e-05, 9.9742e-06),
    9: (0.20153, 7.5542e-03, 2.5464e-02, -1.2484e-02, 1.9587e-03, 1.1513e-04, -5.0596e-05, 2.9767e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-10")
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
