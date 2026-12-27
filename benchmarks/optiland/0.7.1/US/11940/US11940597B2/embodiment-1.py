"""US11940597B2/embodiment-1: telephoto lens, 4 elements, 12.02 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 12.02 / 3.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.485, None),  # 1
    (3.152, 2.237, (1.534, 56)),
    (-11.608, 0.03, None),
    (-100.0, 0.865, (1.634, 23.8)),
    (3.251, 0.258, None),  # 5
    (INF, 1.321, None),  # 6: stop
    (9.412, 0.772, (1.704, 14)),
    (-100.0, 0.103, None),
    (INF, 0.099, None),
    (INF, 0.65, (1.66, 20.4)),  # 10
    (7.877, 4.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.12238, -3.7358e-04, -5.709e-05, -9.23e-05, 2.1168e-05, -4.4445e-06, 2.7818e-08, 0.0),
    3: (0.0, 3.0556e-02, -5.4082e-02, 6.3745e-02, -4.7262e-02, 2.1955e-02, -5.8822e-03, 6.8662e-04),
    4: (0.0, 1.9018e-02, -4.5793e-02, 5.8774e-02, -4.4384e-02, 2.1178e-02, -5.8941e-03, 7.1966e-04),
    5: (-2.3544, -9.2731e-04, 2.3691e-04, 9.2831e-03, -1.0666e-02, 9.6409e-03, -5.0747e-03, 1.1335e-03),
    7: (0.0, 9.5263e-03, 4.122e-04, -6.8598e-03, 2.0336e-02, -2.0508e-02, 1.0941e-02, -2.3297e-03),
    8: (0.0, 1.6495e-02, -2.4221e-02, 4.5044e-02, -6.6503e-02, 7.8895e-02, -5.0947e-02, 1.4855e-02),
    10: (0.0, -4.3399e-02, -2.0658e-02, 2.978e-02, -3.6447e-02, 4.0633e-02, -2.6742e-02, 8.475e-03),
    11: (0.0, -4.8054e-02, 3.2871e-03, 1.8298e-03, -1.1902e-03, 1.9531e-04, 2.3916e-06, 1.1705e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-1")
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
