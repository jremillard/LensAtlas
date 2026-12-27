"""US12242135B2/table-1: camera lens, 6 elements, 10.238 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.238 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.92, 1.55, (1.776, 49.6)),  # 1
    (22.51, 1.902, None),
    (-13.228, 0.6, (1.582, 41.5)),
    (6.264, 3.693, None),
    (12.284, 4.73, (1.888, 40.8)),  # 5
    (-20.663, 0.1, None),
    (INF, 0.76, None),  # 7: stop
    (9.489, 3.515, (1.707, 48.8)),
    (-6.589, 1.147, (1.813, 24.1)),
    (21.003, 4.187, None),  # 10
    (49.705, 3.5, (1.579, 62)),
    (6433.696, 0.52, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.562, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 0.435, None),
]

ASPHERES = {  # surface: K, A4
    3: (0.5442806, 2.165512e-04),
    4: (-1.567027, 5.90281e-04),
    11: (0.0, -1.948717e-03),
    12: (0.0, -8.032534e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242135B2/table-1")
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
