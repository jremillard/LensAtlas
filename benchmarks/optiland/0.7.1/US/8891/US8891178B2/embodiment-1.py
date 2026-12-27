"""US8891178B2/embodiment-1: miniature camera lens, 4 elements, 6.94 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.94 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (7.1805, 1.381, (1.507, 49.27)),  # 1
    (9.4223, 1.907, None),
    (INF, 0.268, None),  # 3: stop
    (-2.35087, 2.146, 1.507),
    (-6.754, 0.05, None),  # 5
    (2.5953, 2.5, (1.507, 2.59)),
    (-1.79827, 0.161, None),
    (-1.39658, 1.857, 1.571),
    (-4.6538, 2.0, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 1.0, None),
    (INF, 0.4, 1.51),
    (INF, 2.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.1117, 1.26874e-02, -1.38445e-04, 6.05008e-05, -4.82932e-07, 0.0, 0.0),
    2: (-99.0, 3.67922e-02, -5.26007e-03, 2.00562e-03, -2.40486e-04, 0.0, 0.0),
    4: (-0.554527, 4.22817e-02, -2.07262e-02, 1.82483e-02, -1.995e-02, 1.22144e-02, -3.02677e-03),
    5: (-2.26933, -1.15197e-02, -1.14195e-03, -2.79449e-04, 5.97993e-05, 3.94351e-06, -2.03893e-06),
    6: (-1.44882, -1.74803e-02, 3.02056e-03, -8.42074e-04, 6.37747e-05, 0.0, 0.0),
    7: (-2.35262, 1.71266e-03, 2.26731e-03, -7.82895e-04, 8.60646e-05, 0.0, 0.0),
    8: (-1.57047, 2.606e-02, -3.3205e-03, 2.48366e-04, 7.6537e-06, 0.0, 0.0),
    9: (-7.33495, 7.09552e-03, 5.51258e-04, -2.34101e-04, 1.2996e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-1")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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
