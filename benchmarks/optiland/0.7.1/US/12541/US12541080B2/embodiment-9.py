"""US12541080B2/embodiment-9: camera lens, 4 elements, 12.26 mm, f/3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 12.26 / 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.459, None),  # 1: stop
    (4.0496, 1.729, (1.545, 56.1)),
    (30.3592, 1.042, None),
    (-2.8902, 1.133, (1.66, 20.4)),
    (-99.046, 0.199, None),  # 5
    (1.9693, 0.485, (1.669, 19.5)),
    (2.3322, 0.426, None),
    (INF, -0.152, None),
    (3.7932, 0.988, (1.587, 28.3)),
    (8.3147, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.021, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.684354, 1.2487347e-03, -2.0433807e-04, 6.5887631e-05, -1.7708486e-05, 1.7573912e-06, -9.4204518e-08, 0.0),
    3: (-4.99986, 5.7085665e-03, -2.0171099e-03, 1.1529652e-03, -5.2318239e-04, 1.4432597e-04, -2.261737e-05, 1.5199613e-06),
    4: (-14.5672, -4.9020065e-03, 1.3606891e-02, -8.7525314e-03, 3.5191197e-03, -8.7617612e-04, 1.2205678e-04, -7.1962682e-06),
    5: (-99.0, -1.6176068e-02, 1.8464152e-02, -9.0700798e-03, 2.5858182e-03, -4.0674408e-04, 2.6461763e-05, 2.2474131e-07),
    6: (-6.24954, -1.4689728e-03, -1.4041519e-02, 1.2461106e-02, -6.263827e-03, 1.7576044e-03, -2.5984746e-04, 1.5967365e-05),
    7: (-7.2602, -7.098344e-03, -8.5438993e-03, 8.2667129e-03, -3.9601389e-03, 1.00837e-03, -1.2639044e-04, 6.4033066e-06),
    9: (1.44123, -3.9928258e-02, 1.1411205e-02, -6.4055184e-03, 2.5279501e-03, -7.088132e-04, 1.1701387e-04, -8.0406275e-06),
    10: (0.491521, -9.521004e-03, 8.1192313e-04, -1.1012309e-03, 4.5446288e-04, -1.0881458e-04, 1.4410038e-05, -8.2315242e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-9")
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
