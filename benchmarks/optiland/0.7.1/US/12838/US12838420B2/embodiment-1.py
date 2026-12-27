"""US12838420B2/embodiment-1: wide-angle lens, 3 elements, 0.51 mm, f/3.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 15.0
STOP = 5
EPD = 0.51 / 3.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2, (1.517, 64.2)),  # 1
    (INF, 0.01, (1.485, 53.2)),
    (INF, 0.162, (1.51, 63.4)),
    (0.3735, 0.368, None),
    (INF, 0.071, None),  # 5: stop
    (0.3599, 0.315, (1.54, 59.7)),
    (-0.2606, 0.118, None),
    (-0.332, 0.255, (1.697, 16.3)),
    (INF, 0.01, (1.485, 53.2)),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.01, (1.485, 53.2)),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.705045, 6.1294e+00, 1.19e+01, 2.6931e+02, 1.5664e+03, 1.8653e+04, 0.0),
    6: (-0.0496304, -5.2848e+00, 1.3276e+02, -4.3633e+03, 6.7543e+04, -4.5985e+05, 0.0),
    7: (-0.423889, 1.4995e+01, -9.6878e+01, 3.8553e+03, -1.0682e+05, 1.3028e+06, -6.0425e+06),
    8: (-0.438008, 1.2919e+01, -2.5127e+02, 4.8031e+03, -1.6958e+05, 3.2969e+06, -3.2058e+07),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12838420B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
