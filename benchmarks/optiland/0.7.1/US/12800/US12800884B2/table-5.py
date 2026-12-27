"""US12800884B2/table-5: camera lens, 4 elements, 18.61 mm. Optiland 0.7.1.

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
    (15.9944, 1.5, (1.535, 55.73)),  # 1
    (34.539, 0.6, None),
    (INF, 2.8, (1.717, 29.5)),
    (INF, 2.95, (1.717, 29.5)),
    (INF, 3.0, None),  # 5
    (-92.422, 1.0, (1.544, 55.99)),
    (-5.4456, 0.7, None),  # 7: stop
    (-4.3148, 1.0, (1.639, 23.49)),
    (-6.5954, 0.5, None),
    (-10.0592, 1.0, (1.661, 20.38)),  # 10
    (-11.0292, 10.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.5946, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.5142e-05, -4.1968e-07, -3.8182e-08, 0.0),
    2: (0.0, 7.4387e-05, 6.6783e-07, 1.5635e-07, 0.0),
    6: (0.0, -2.6865e-05, 6.4982e-07, -1.3644e-06, -5.5745e-07),
    7: (0.0, 1.9276e-05, -7.4418e-07, 5.3075e-07, 2.2793e-07),
    8: (0.0, 6.45e-05, 3.0529e-05, 8.3788e-06, 2.3205e-06),
    9: (0.0, -4.3435e-05, -8.6537e-06, 1.3863e-06, 8.7939e-07),
    10: (0.0, 4.5416e-05, -1.622e-06, -2.2711e-06, -3.2509e-07),
    11: (0.0, -3.7768e-05, 2.1799e-06, 7.336e-07, -3.6257e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800884B2/table-5")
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
