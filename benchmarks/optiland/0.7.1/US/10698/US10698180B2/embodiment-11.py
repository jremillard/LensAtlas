"""US10698180B2/embodiment-11: wide-angle lens, 6 elements, 1.11 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.11 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.066, 1.2, (1.786, 43.9)),  # 1
    (4.874, 1.796, None),
    (18.113, 0.7, (1.544, 55.9)),
    (3.379, 2.728, None),
    (-20.504, 2.984, (1.669, 19.5)),  # 5
    (-6.719, 3.988, None),
    (INF, 0.045, None),  # 7: stop
    (6.578, 1.151, (1.614, 26)),
    (-5.118, 0.977, None),
    (17.825, 1.035, (1.669, 19.5)),  # 10
    (2.073, 0.6, None),
    (3.214, 3.5, (1.544, 55.9)),
    (-1.076, 0.125, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (14.111, 4.3232e-03, -1.8445e-04, -3.001e-06, 8.6146e-08, 0.0),
    4: (-0.38329, -5.7896e-03, 1.2005e-03, -1.444e-04, 6.5636e-06, 0.0),
    5: (2.4926, -9.4488e-03, 4.6293e-04, 2.5229e-05, -1.0781e-06, 0.0),
    6: (-0.43251, -3.96e-03, 6.0019e-04, -3.5634e-05, 1.9e-06, 0.0),
    8: (-12.936, 7.4263e-03, 1.3408e-03, -5.8959e-04, -1.4467e-03, 0.0),
    9: (5.1343, 4.3171e-04, -2.2639e-03, 8.0785e-03, -4.2272e-03, 0.0),
    10: (-81.571, -6.9622e-02, -3.989e-03, 8.4837e-03, -2.6766e-03, 0.0),
    11: (-1.0293, -7.9857e-02, 1.6152e-02, -2.4554e-03, 8.5171e-05, 1.0094e-05),
    12: (-0.31103, -4.2299e-03, -1.5869e-05, -2.2249e-05, 1.3724e-05, -1.7171e-06),
    13: (-2.4772, 6.9274e-03, -1.5053e-03, 6.0341e-04, -5.0372e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698180B2/embodiment-11")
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
