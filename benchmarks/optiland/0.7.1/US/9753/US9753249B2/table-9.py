"""US9753249B2/table-9: camera lens, 6 elements, 8.21 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.21 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.9, 2.58, (1.603, 38)),  # 1
    (4.461, 0.552, None),
    (6.795, 2.231, (1.804, 46.6)),
    (12.428, 0.611, None),
    (INF, -0.461, None),  # 5: stop
    (5.08, 0.82, (1.804, 46.6)),
    (4.991, 1.175, None),
    (-4.656, 2.6, (1.741, 52.6)),
    (-4.991, 0.1, None),
    (7.255, 3.278, (1.804, 46.6)),  # 10
    (-6.801, 0.253, None),
    (-4.309, 3.8, (1.66, 20.4)),
    (-35.466, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.465, None),
]

ASPHERES = {  # surface: K, A4, A6
    6: (-0.46982, 8.6744e-04, 1.5344e-04),
    7: (0.49412, -2.0451e-04, 2.2357e-04),
    10: (-1.1841, -2.3287e-05, -1.2097e-05),
    11: (-2.7054, 2.4485e-04, -1.9518e-05),
    12: (-3.0583, 1.4356e-03, -4.0032e-05),
    13: (1.7345, 3.5885e-03, -4.1211e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-9")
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
