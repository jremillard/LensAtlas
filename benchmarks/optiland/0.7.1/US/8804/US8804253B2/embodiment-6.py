"""US8804253B2/embodiment-6: miniature camera lens, 5 elements, 4.23 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.192, None),  # 1: stop
    (1.57328, 0.522, (1.569, 71.3)),
    (8.5776, 0.103, None),
    (-11.7911, 0.275, (1.634, 23.8)),
    (7.3908, 0.13, None),  # 5
    (2.06725, 0.275, (1.544, 55.9)),
    (2.07191, 0.707, None),
    (18.747, 0.559, (1.544, 55.9)),
    (-3.4437, 0.387, None),
    (-30.9182, 0.685, (1.544, 55.9)),  # 10
    (2.24612, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.524072, -6.00458e-03, -1.73646e-02, -4.22009e-02, 2.11808e-02, -3.86145e-02, 0.0),
    3: (-1.0, -3.19196e-02, -1.01897e-01, -2.79502e-02, 1.25143e-01, -8.38965e-02, 0.0),
    4: (8.62106, 1.79681e-01, -1.90074e-01, 1.93282e-01, -5.50384e-02, -2.5003e-03, 0.0),
    5: (-1.0, 1.29569e-01, 4.24791e-02, 2.26998e-02, 2.42155e-02, -1.50838e-02, 0.0),
    6: (-1.6489, -2.57074e-01, 1.92882e-01, -1.71504e-01, 1.91775e-01, -3.99901e-02, 0.0),
    7: (-5.15045, -1.29521e-01, 3.33587e-02, 3.92944e-02, -2.98986e-02, 3.66977e-02, 4.24777e-04),
    8: (-1.0, 3.74251e-03, 2.22491e-02, -1.00815e-01, 1.101e-01, -5.83441e-02, 1.15391e-02),
    9: (-3.96485, 5.10663e-03, -1.10455e-02, 4.50787e-03, 6.27601e-03, -3.35486e-03, 3.16525e-04),
    10: (-1.0, -1.70262e-01, 1.17488e-02, 1.9973e-02, -3.69322e-03, 6.30742e-04, -2.48583e-04),
    11: (-0.955826, -1.62983e-01, 6.12811e-02, -2.10808e-02, 4.96922e-03, -6.85044e-04, 3.98711e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8804253B2/embodiment-6")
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
