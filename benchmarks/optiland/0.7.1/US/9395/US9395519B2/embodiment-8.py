"""US9395519B2/embodiment-8: miniature camera lens, 6 elements, 3.75 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.236, None),  # 1: stop
    (1.636, 0.356, (1.544, 55.9)),
    (3.223, 0.144, None),
    (3.768, 0.578, (1.544, 55.9)),
    (-6.106, 0.05, None),  # 5
    (-8.507, 0.25, (1.639, 23.5)),
    (5.136, 0.381, None),
    (-67.955, 0.304, (1.639, 23.5)),
    (101.17, 0.323, None),
    (2.943, 0.425, (1.544, 55.9)),  # 10
    (-1.382, 0.095, None),
    (-2.067, 0.4, (1.544, 55.9)),
    (1.323, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.383, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1022, -3.3271e-02, -1.0104e-02, -1.6348e-02, 0.0, 0.0, 0.0, 0.0),
    3: (8.4654, -1.2468e-01, 2.4856e-03, -4.6428e-02, 4.0385e-02, 0.0, 0.0, 0.0),
    4: (-90.0, 8.9236e-02, -3.9396e-01, 6.1178e-01, -5.4721e-01, 2.1381e-01, 0.0, 0.0),
    5: (-19.183, -3.364e-01, 3.4291e-01, -2.9587e-01, 1.3032e-01, -2.3333e-02, 0.0, 0.0),
    6: (25.246, -2.9575e-01, 4.4375e-01, -5.1248e-01, 4.0005e-01, -1.1132e-01, 0.0, 0.0),
    7: (-90.0, 2.663e-02, 6.4214e-02, -1.9209e-01, 1.7422e-01, -4.8291e-02, 0.0, 0.0),
    8: (90.0, -1.9175e-01, 1.8507e-01, -1.0489e-01, -8.7397e-02, 3.2644e-02, 0.0, 0.0),
    9: (-41.439, -3.4861e-01, 3.5023e-01, -3.5701e-01, 3.7095e-01, -3.135e-01, 1.1318e-01, 0.0),
    10: (-68.931, 5.5318e-02, -1.8699e-01, 8.6065e-02, 9.5899e-03, -6.8885e-02, 2.6564e-02, 0.0),
    11: (-6.8621, 1.8592e-01, 2.4604e-02, -1.9576e-01, 1.2586e-01, -3.9562e-02, 7.4733e-03, -7.0271e-04),
    12: (-0.11737, 5.3952e-02, 3.5706e-02, -3.5899e-02, 1.3782e-02, -2.3748e-03, 1.5733e-04, 0.0),
    13: (-10.202, -1.0746e-01, 7.7066e-02, -5.1118e-02, 2.095e-02, -4.9039e-03, 5.9808e-04, -2.9555e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-8")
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
