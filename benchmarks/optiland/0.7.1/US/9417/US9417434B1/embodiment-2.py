"""US9417434B1/embodiment-2: miniature camera lens, 6 elements, 4.82 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.82 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (1.457, 0.615, (1.544, 55.9)),
    (7.214, 0.055, None),
    (7.114, 0.23, (1.64, 23.3)),
    (2.528, 0.257, None),  # 5
    (1.933, 0.741, (1.544, 55.9)),
    (3.852, 0.423, None),
    (-1.545, 0.266, (1.64, 23.3)),
    (-2.204, 0.307, None),
    (-2.857, 0.488, (1.544, 55.9)),  # 10
    (-19.801, 0.05, None),
    (-43.29, 0.985, (1.64, 23.3)),
    (-17.974, 0.2, None),
    (INF, 0.248, (1.517, 64.2)),
    (INF, 0.167, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.12718, -1.286e-02, -2.4541e-02, 3.4839e-02, -8.6955e-02, 7.304e-02, -4.0788e-02),
    3: (-1.0, -8.9762e-02, 1.3323e-01, -6.7839e-02, -1.7173e-01, 1.8997e-01, -6.3126e-02),
    4: (39.195, -1.7783e-01, 3.5819e-01, -2.8381e-01, 5.9882e-03, 1.5542e-01, -7.423e-02),
    5: (-14.625, -6.8729e-02, 2.4564e-01, -1.6044e-01, 9.075e-02, 4.6076e-02, -3.3975e-03),
    6: (-1.0, -1.1279e-01, 6.1066e-02, -9.7025e-03, 6.2132e-02, -2.676e-02, 3.6183e-02),
    7: (1.5009, -5.9968e-02, -1.3833e-01, 3.6815e-02, -2.3661e-02, -6.6385e-02, 7.2648e-02),
    8: (-1.0, 4.7078e-02, -4.636e-01, 2.8867e-01, -4.6729e-01, 2.4733e-01, 1.1586e-02),
    9: (1.6409, 1.7804e-01, -2.7335e-01, 1.6811e-01, -9.7365e-03, 4.8078e-03, 1.2087e-03),
    10: (-17.541, -3.0692e-01, -2.3638e-02, -8.7088e-03, -3.2491e-02, -5.5958e-02, 9.4652e-02),
    11: (-1.0, -1.962e-01, 5.704e-02, 2.0452e-04, -2.2124e-02, 1.7412e-02, -3.8062e-03),
    12: (-50.0, 1.1646e-02, 8.2207e-03, -6.0496e-03, 9.6119e-04, 1.3237e-04, -5.8389e-05),
    13: (-90.0, 8.2326e-03, 8.9025e-04, -3.0102e-03, 8.6102e-04, -1.4336e-04, 8.1231e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417434B1/embodiment-2")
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
