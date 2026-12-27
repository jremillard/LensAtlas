"""US12800884B2/table-3: camera lens, 3 elements, 18.61 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.61 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.4946, 1.5, (1.535, 55.73)),  # 1
    (24.9858, 0.8, None),
    (INF, 3.0, (1.717, 29.5)),
    (INF, 3.3, (1.717, 29.5)),
    (INF, 2.0, None),  # 5
    (-47.635, 1.0, (1.544, 55.99)),
    (-5.9554, 0.7, None),  # 7: stop
    (-4.6803, 1.0, (1.639, 23.49)),
    (-7.2662, 11.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 2.2406, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.5528e-05, -1.3505e-06, -4.0319e-08, 0.0),
    2: (0.0, 6.285e-05, 1.3454e-06, 6.3285e-08, 0.0),
    6: (0.0, -2.8941e-05, 1.186e-05, 8.4266e-07, -4.2724e-07),
    7: (0.0, -2.0255e-06, -1.2545e-05, -9.3667e-07, 4.3281e-07),
    8: (0.0, 2.7047e-05, 1.9673e-05, 3.5298e-06, 3.3037e-07),
    9: (0.0, -5.21e-06, -7.4473e-06, 3.0452e-07, 5.7464e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800884B2/table-3")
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
