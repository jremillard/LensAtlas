"""US12800884B2/table-7: camera lens, 6 elements, 18.61 mm. Optiland 0.7.1.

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
    (7.7388, 1.2, (1.535, 55.73)),  # 1
    (7.8463, 1.2, None),
    (INF, 3.0, (1.717, 29.5)),
    (INF, 3.25, (1.717, 29.5)),
    (INF, 2.0, None),  # 5
    (20.9024, 0.8668, (1.544, 55.99)),
    (-6.6007, 0.5711, None),  # 7: stop
    (-5.1367, 0.8, (1.639, 23.49)),
    (-9.8419, 0.8, None),
    (-3.4906, 0.789, (1.661, 20.38)),  # 10
    (-3.6985, 0.1, None),
    (4.8382, 0.7286, (1.639, 23.49)),
    (3.7149, 0.3625, None),
    (4.2622, 0.8, (1.535, 55.73)),
    (5.091, 5.4139, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.5946, None),
    (INF, 3.695014, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.6837e-05, -9.8569e-07, -1.2347e-07, 0.0),
    2: (0.0, 5.9549e-05, 2.0603e-07, 1.9592e-07, 0.0),
    6: (0.0, 1.8345e-04, 8.2741e-06, -1.3488e-06, -4.747e-07),
    7: (0.0, -1.4682e-04, -4.9832e-06, 7.1204e-07, 1.9086e-07),
    8: (0.0, 2.289e-04, 3.6276e-05, 8.6168e-06, 2.3967e-06),
    9: (0.0, -1.4794e-04, -3.206e-06, 3.4719e-06, 1.4639e-06),
    10: (0.0, -2.1454e-04, -1.7495e-05, -1.1792e-06, -4.7828e-07),
    11: (0.0, 2.8802e-04, 2.5376e-05, 1.8281e-06, -7.8154e-08),
    12: (0.0, 2.6613e-05, 6.9002e-07, 2.5975e-07, -6.1788e-09),
    13: (0.0, -2.2587e-05, -3.1238e-06, -7.7703e-07, -6.5644e-08),
    14: (0.0, 3.6841e-05, 6.4672e-06, 1.0073e-06, 5.2552e-08),
    15: (0.0, 3.6841e-05, 6.4672e-06, 1.0073e-06, 5.2552e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 6, 3: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800884B2/table-7")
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
