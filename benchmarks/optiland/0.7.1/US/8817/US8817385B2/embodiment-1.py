"""US8817385B2/embodiment-1: miniature camera lens, 5 elements, 3.16 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.16 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.212, None),  # 1: stop
    (1.27, 0.497, (1.544, 55.9)),
    (6.301, 0.169, None),
    (6.829, 0.24, (1.64, 23.3)),
    (1.937, 0.117, None),  # 5
    (12.908, 0.425, (1.544, 55.9)),
    (-1.34, 0.245, None),
    (-0.801, 0.297, (1.64, 23.3)),
    (-0.934, 0.105, None),
    (-9.363, 1.0, (1.544, 55.9)),  # 10
    (1.85, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.51201, -6.2634e-02, 3.3366e-01, -1.2087e+00, 1.7837e+00, -2.6578e-01, -1.4697e+00, 0.0),
    3: (2.0605, -1.1443e-01, -3.2925e-03, 3.3384e-01, -9.3256e-01, -6.4624e-01, 4.1673e-01, 0.0),
    4: (-5.0251, -5.9601e-01, 6.5348e-01, -7.1405e-01, -6.421e-01, -4.5829e-01, 1.0984e+00, 0.0),
    5: (-14.652, -2.9037e-01, 5.1397e-01, -4.7797e-01, -1.0257e-02, -1.201e-02, -3.5308e-03, 0.0),
    6: (-25.859, -1.4274e-01, 4.8759e-02, 6.8035e-01, -2.0206e-01, -1.694e+00, 2.886e+00, -1.9127e+00),
    7: (0.30123, 6.7097e-02, 5.4985e-02, 1.0554e-01, 5.2889e-01, -4.5973e-01, 7.5081e-02, 4.2426e-03),
    8: (-1.9594, 2.2655e-01, -3.6343e-01, 9.6867e-01, -1.0445e+00, 1.8527e-01, 3.3075e-01, -4.243e-01),
    9: (-0.76832, 2.3688e-01, -1.3167e-01, 2.1786e-01, 7.9913e-02, -1.7207e-01, -1.3861e-01, 1.2263e-01),
    10: (-13.402, -3.533e-01, 1.0374e-01, 3.4265e-02, -2.2294e-02, -2.6897e-02, -1.6869e-02, 2.4102e-02),
    11: (-10.131, -1.113e-01, 5.4746e-02, -2.4847e-02, 6.5472e-03, -9.3365e-04, 8.0784e-06, 1.1641e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-1")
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
