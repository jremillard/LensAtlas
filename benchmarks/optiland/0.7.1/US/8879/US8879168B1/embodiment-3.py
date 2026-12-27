"""US8879168B1/embodiment-3: miniature camera lens, 4 elements, 1.31 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.31 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.004, None),  # 1: stop
    (3.268, 0.452, (1.544, 55.9)),
    (-0.963, 0.068, None),
    (-10.424, 0.23, (1.634, 23.8)),
    (1.489, 0.098, None),  # 5
    (-1.047, 0.518, (1.544, 55.9)),
    (-0.411, 0.05, None),
    (1.088, 0.28, (1.634, 23.8)),
    (0.5, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.167, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.348, -2.8684e-01, -6.1649e+00, 4.7883e+01, -3.6032e+02, 0.0, 0.0, 0.0),
    3: (-1.0, -4.8796e+00, 2.9166e+01, -1.116e+02, 1.2787e+02, 0.0, 0.0, 0.0),
    4: (10.0, -8.2575e+00, 3.2329e+01, -4.5451e+01, -3.3899e+02, 1.12e+03, 0.0, 0.0),
    5: (-90.0, -2.952e+00, 1.1669e+01, -2.7335e+01, 2.2715e+01, 0.0, 0.0, 0.0),
    6: (-5.3653, -2.68e+00, 2.472e+01, -8.8206e+01, 1.7955e+02, -2.1135e+02, 1.3319e+02, -3.4655e+01),
    7: (-1.5455, -7.4015e-01, 4.8293e+00, -1.7426e+01, 4.8988e+01, -5.8496e+01, 2.31e+01, 5.0224e-02),
    8: (-38.756, 3.6178e-01, -1.7712e+00, 3.8348e+00, -5.9033e+00, 4.128e+00, -1.0713e+00, 0.0),
    9: (-5.3344, -5.8971e-01, 1.6589e+00, -2.9957e+00, 2.9644e+00, -1.6841e+00, 5.0376e-01, -5.8251e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-3")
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
