"""US8411377B2/table-19: miniature camera lens, 4 elements, 2.2 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.55569, 0.329, (1.544, 55.9)),  # 1
    (-2.11337, -0.041, None),
    (INF, 0.445, None),  # 3: stop
    (-1.02655, 0.293, (1.544, 55.9)),
    (-0.98063, 0.1, None),  # 5
    (-1.35529, 0.392, (1.544, 55.9)),
    (-1.27213, 0.04, None),
    (1.92172, 0.651, (1.634, 23.8)),
    (1.02868, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-50.0, 2.64285e-02, -1.53304e+00, 1.77197e+00, -9.82509e+00, 3.02281e+01, -5.47439e+01),
    2: (4.48476, -3.67548e-01, 1.28552e+00, -1.66155e+01, 6.99811e+01, -9.51422e+01, -5.07121e+01),
    4: (-1.0, -4.15842e-01, 2.91656e+00, 6.99294e-01, -7.56293e+01, 2.91917e+02, -3.34071e+02),
    5: (0.846549, 9.1964e-01, -9.18498e-01, 4.98548e-01, 5.23165e-01, -1.10786e+01, 2.76037e+01),
    6: (-37.9381, 5.23072e-01, 2.08744e+00, -1.8536e+01, 5.21574e+01, -7.26997e+01, 3.91002e+01),
    7: (-28.4296, -3.89676e-01, 1.92783e+00, -4.30613e+00, 3.61794e+00, -1.76083e+00, 1.24751e-01),
    8: (1.65013, -6.16015e-01, -2.93905e-01, 9.09998e-01, -8.19278e-01, -1.43524e+00, 6.64409e-01),
    9: (-5.90907, -2.63883e-01, 1.71047e-01, -1.21653e-01, 5.01993e-02, -1.66989e-02, 3.76175e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-19")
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
