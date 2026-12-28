"""US12481131B2/embodiment-3: wide-angle lens, 8 elements, 3.89 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.89 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.94, 1.0, (1.734, 51.5)),  # 1
    (4.16, 2.238, None),
    (10.09, 3.108, (1.686, 18.4)),
    (21.77, 1.267, None),
    (-7.89, 3.641, (1.729, 54.7)),  # 5
    (-7.3, 0.302, None),
    (INF, -0.202, None),  # 7: stop
    (15.8, 2.356, (1.804, 46.6)),
    (-5.54, 0.005, (1.55, 43.9)),
    (-5.54, 0.6, (1.741, 27.8)),  # 10
    (23.3, 0.1, None),
    (8.07, 2.387, (1.729, 54.7)),
    (-17.36, 1.393, None),
    (16.8, 1.043, (1.66, 20.4)),
    (21.64, 1.212, None),  # 15
    (-9.46, 0.7, (1.959, 17.5)),
    (-14.61, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.157, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (4.49014, 4.204785e-04, 5.8725037e-05, -9.7643387e-06, 1.0145394e-06, -5.409815e-08, 1.0469959e-09),
    4: (43.341, 2.070181e-03, 6.8394532e-05, -7.039394e-06, 2.1627955e-06, -1.7648604e-07, 1.0758146e-09),
    14: (11.5111, 1.9869302e-03, -5.8785357e-05, -1.0462156e-05, -1.0356228e-07, 2.3945367e-09, 0.0),
    15: (27.7343, 4.842187e-03, -1.944822e-05, 1.5288607e-06, -1.5592507e-06, 3.7378191e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-3")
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
