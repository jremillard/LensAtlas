"""US8405919B2/embodiment-4: miniature camera lens, 4 elements, 2.93 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.93 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.53959, 0.53, (1.544, 55.9)),  # 1
    (-13.4698, 0.022, None),
    (INF, 0.354, None),  # 3: stop
    (2.77821, 0.262, (1.53, 55.8)),
    (1.89237, 0.428, None),  # 5
    (-2.68567, 0.625, (1.53, 55.8)),
    (-0.65735, 0.07, None),
    (1.66352, 0.309, (1.53, 55.8)),
    (0.54309, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.80271, -3.20907e-02, -8.61624e-02, 6.73102e-02, -1.39356e-01, 5.44924e-02, 0.0),
    2: (-3.71459, -1.67511e-01, 3.98284e-02, -1.65231e-01, 3.07496e-01, -2.11803e-01, 0.0),
    4: (3.75685, -3.42877e-01, -3.82477e-02, 6.4573e-03, 4.12355e-01, -1.09434e-01, -9.71971e-02),
    5: (0.0372465, -2.01865e-01, -1.0279e-01, 1.11264e-01, 7.9916e-02, -2.0956e-01, 1.49611e-01),
    6: (-13.6576, 7.9877e-02, -1.21614e-01, 1.55182e-01, -1.74899e-01, 9.22729e-02, -4.60717e-02),
    7: (-4.17314, -1.58522e-01, 6.56962e-02, 9.04205e-02, -5.84104e-02, 1.74592e-02, -5.73781e-03),
    8: (-6.87488, -2.30986e-01, 1.04081e-01, -1.99279e-02, -6.68312e-04, 1.51344e-03, -3.32728e-04),
    9: (-4.44098, -1.59404e-01, 7.7447e-02, -2.88514e-02, 5.15643e-03, -1.08053e-04, -6.53602e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405919B2/embodiment-4")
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
