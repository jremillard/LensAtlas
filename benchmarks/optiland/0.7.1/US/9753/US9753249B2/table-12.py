"""US9753249B2/table-12: camera lens, 6 elements, 8.87 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.87 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.99, 0.75, (1.603, 38)),  # 1
    (7.094, 1.095, None),
    (11.015, 1.913, (1.804, 46.6)),
    (43.579, 5.616, None),
    (6.137, 1.267, (1.544, 56)),  # 5
    (6.578, 0.683, None),
    (INF, 0.592, None),  # 7: stop
    (-8.932, 3.372, (1.741, 52.6)),
    (-7.429, 0.1, None),
    (5.624, 3.924, (1.544, 56)),  # 10
    (-9.662, 0.146, None),
    (-12.333, 3.322, (1.66, 20.4)),
    (7.231, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.224, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (-1.6343, 3.1621e-05, 4.1758e-05),
    6: (-1.4237, -9.2043e-04, 8.8975e-05),
    8: (0.20673, 0.0, 0.0),
    9: (-0.16948, 0.0, 0.0),
    10: (-0.75953, -1.4529e-04, -6.2186e-06),
    11: (-7.5026, -5.9395e-05, -1.1683e-05),
    12: (0.082804, 1.2932e-03, -3.4402e-05),
    13: (0.28098, 1.9761e-03, 4.559e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-12")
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
