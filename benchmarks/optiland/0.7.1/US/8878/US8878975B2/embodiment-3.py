"""US8878975B2/embodiment-3: miniature camera lens, 4 elements, 3.55 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.55 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.24924, 0.485, (1.544, 55.9)),
    (62.1118, 0.03, None),
    (-5.0221, 0.256, (1.65, 21.4)),
    (25.2496, 0.502, None),  # 5
    (-2.49626, 1.014, (1.544, 55.9)),
    (-1.16872, 0.557, None),
    (-2.48977, 0.32, (1.544, 55.9)),
    (2.28928, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 10
    (INF, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.571935, 1.19684e-02, -7.0519e-02, 2.06863e-01, -6.69376e-01, 0.0, 0.0, 0.0),
    3: (1.0, -6.6579e-02, -9.99041e-02, -4.93791e-02, -3.30365e-01, 0.0, 0.0, 0.0),
    4: (-31.2289, 1.88362e-01, 8.29874e-03, -1.66602e-01, 1.12477e-01, 5.46547e-02, 0.0, 0.0),
    5: (662.391, 3.47638e-01, -3.45047e-02, 2.0132e-01, 0.0, 0.0, 0.0, 0.0),
    6: (2.74106, -2.99671e-02, 3.26709e-02, -2.49088e-02, -2.88412e-01, 4.31273e-01, -5.31599e-02, -3.44417e-01),
    7: (-4.10601, -1.51867e-01, 1.13243e-01, -3.42783e-02, -9.08267e-03, 9.5152e-03, -1.17512e-03, -4.93496e-04),
    8: (-2.00904, -7.22113e-02, 3.04849e-02, -1.8333e-03, -5.23816e-04, -1.20641e-04, 4.45191e-05, -1.52191e-06),
    9: (-15.6081, -7.37793e-02, 2.9347e-02, -8.53251e-03, 1.31579e-03, -2.91718e-05, -1.88008e-05, 1.70109e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-3")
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
