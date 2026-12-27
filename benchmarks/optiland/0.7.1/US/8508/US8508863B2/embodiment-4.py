"""US8508863B2/embodiment-4: miniature camera lens, 4 elements, 2.1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.1 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.17177, 0.447, (1.566, 61.1)),  # 1
    (-4.2252, -0.035, None),
    (INF, 0.396, None),  # 3: stop
    (-4.0294, 0.243, (1.64, 23.3)),
    (3.8678, 0.126, None),  # 5
    (-1.8554, 0.568, (1.544, 55.9)),
    (-0.58818, 0.03, None),
    (0.86321, 0.3, (1.544, 55.9)),
    (0.46845, 0.6, None),
    (INF, 0.21, (1.516, 64.1)),  # 10
    (INF, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.57005, -1.01332e-01, -3.91465e-01, 4.52825e-01, -1.57154e+00, 0.0, 0.0, 0.0),
    2: (-60.0293, -4.42145e-01, 1.28401e-01, -1.14462e+00, 1.94223e+00, 0.0, 0.0, 0.0),
    4: (1.0, -9.1391e-01, 2.36973e-01, 5.16425e-01, -4.32059e-01, 3.47461e+00, 0.0, 0.0),
    5: (-90.0, -3.05534e-01, -1.09835e-01, 1.75254e-01, 0.0, 0.0, 0.0, 0.0),
    6: (4.14981, 7.76091e-01, -3.85483e+00, 1.87193e+01, -6.38267e+01, 1.34058e+02, -1.48699e+02, 6.77412e+01),
    7: (-3.98639, -8.355e-01, 1.72886e+00, -2.1343e+00, -4.14673e-01, 4.65982e+00, -2.78454e+00, -3.43171e-01),
    8: (-6.07692, -1.5146e-01, 1.25576e-01, -1.30397e-01, 1.3706e-01, -8.3861e-02, 2.49865e-02, -2.82208e-03),
    9: (-3.89148, -1.99803e-01, 1.84935e-01, -1.48683e-01, 7.62721e-02, -1.90963e-02, 3.84199e-04, 4.4589e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508863B2/embodiment-4")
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
