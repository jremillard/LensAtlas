"""US9753249B2/table-1: camera lens, 7 elements, 8.74 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.74 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (163.934, 0.75, (1.603, 38)),  # 1
    (6.857, 0.379, None),
    (8.582, 1.843, (1.8, 42.2)),
    (25.051, 1.895, None),
    (INF, -0.392, None),  # 5: stop
    (7.635, 2.346, (1.816, 46.6)),
    (7.335, 1.115, None),
    (-87.675, 1.899, (1.755, 52.3)),
    (-7.707, 0.1, None),
    (10.574, 4.279, (1.806, 40.9)),  # 10
    (-5.501, 0.01, (1.514, 38.8)),
    (-5.499, 3.8, (1.847, 23.8)),
    (9.274, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.979, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (25.0, -9.6626e-05, -2.1707e-05),
    2: (0.37464, 3.2339e-04, -1.9065e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-1")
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
