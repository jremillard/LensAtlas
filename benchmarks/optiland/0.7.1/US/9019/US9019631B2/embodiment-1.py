"""US9019631B2/embodiment-1: miniature camera lens, 2 elements, 2.93 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.93 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.098, None),  # 1: stop
    (1.169, 0.617, (1.535, 56.3)),
    (31.25, 0.542, None),
    (-4.906, 1.426, (1.65, 21.4)),
    (6.528, 0.3, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.414, -9.7597e-02, 1.6556e+00, -1.0401e+01, 2.7814e+01, -3.0023e+01, 0.0),
    3: (-1.0, -1.315e-01, -8.936e-01, 1.7536e+00, -3.3903e+00, 1.1591e+00, 0.0),
    4: (-15.582, -4.6681e-01, 5.5022e-01, -7.5208e+00, 2.5377e+01, -4.1918e+01, 0.0),
    5: (-30.0, -1.2441e-01, 1.6275e-01, -2.2289e-01, 1.675e-01, -6.8098e-02, 1.1267e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019631B2/embodiment-1")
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
