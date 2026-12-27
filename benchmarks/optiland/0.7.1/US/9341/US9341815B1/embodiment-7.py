"""US9341815B1/embodiment-7: miniature camera lens, 3 elements, 2.36 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.36 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51, 0.85, (1.57, 30.2)),  # 1
    (-5.516, 0.02, None),
    (INF, 0.391, None),  # 3: stop
    (-0.885, 0.408, (1.57, 30.2)),
    (-0.497, 0.035, None),  # 5
    (29.27, 0.3, (1.57, 30.2)),
    (0.719, 0.4, None),
    (INF, 0.21, (1.511, 64.2)),
    (INF, 0.468, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.3078, -9.8572e-02, 5.1387e-02, -2.6114e-01, 8.8374e-02, 0.0, 0.0, 0.0),
    2: (2.8399, -1.5837e-01, -1.1279e+00, 7.0505e+00, -1.3679e+01, 0.0, 0.0, 0.0),
    4: (-3.2032, -6.9751e-01, -5.4653e+00, 7.3725e+01, -3.6506e+02, 1.1721e+03, -1.7678e+03, 0.0),
    5: (-5.5086, -4.5776e+00, 3.6716e+01, -1.8716e+02, 5.7319e+02, -8.6214e+02, 4.8177e+02, 0.0),
    6: (90.0, -3.4541e+00, 2.6975e+01, -1.3154e+02, 3.9706e+02, -7.0866e+02, 6.8456e+02, -2.7542e+02),
    7: (-12.226, -9.7885e-01, 2.9724e+00, -6.529e+00, 8.0341e+00, -4.2567e+00, -4.864e-01, 9.7757e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-7")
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
