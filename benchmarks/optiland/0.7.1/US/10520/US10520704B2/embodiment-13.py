"""US10520704B2/embodiment-13: miniature camera lens, 6 elements, 4.91 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.91 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.685, 2.188, (1.883, 40.8)),  # 1
    (-6.436, 1.759, None),
    (-4.613, 1.2, (1.671, 19.5)),
    (-29.55, 0.577, None),
    (-7.098, 1.342, (1.671, 19.5)),  # 5
    (-4.554, -0.5, None),
    (INF, 0.892, None),  # 7: stop
    (-35.286, 1.604, (1.534, 55.9)),
    (-6.39, 2.597, None),
    (4.284, 3.285, (1.534, 55.9)),  # 10
    (-2.67, 0.234, None),
    (-1.613, 1.086, (1.671, 19.5)),
    (-5.253, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.2836, 1.2146e-03, -7.5021e-05, 1.9047e-06, 0.0),
    2: (-8.6845, 1.601e-03, -1.5249e-04, 5.3292e-06, 0.0),
    3: (-9.0513, -2.612e-03, 2.5919e-04, 3.1332e-05, 0.0),
    4: (59.745, 4.4887e-03, 6.2599e-04, 7.0534e-05, 0.0),
    5: (9.3818, -3.4946e-03, 1.4167e-03, -8.257e-05, 0.0),
    6: (0.015863, -9.4626e-04, 4.7852e-04, -5.0379e-05, 0.0),
    8: (99.0, -3.9721e-03, 1.6255e-04, -4.4131e-06, 0.0),
    9: (2.5704, -7.3677e-03, 3.7219e-04, -1.473e-05, 0.0),
    10: (-0.077425, -4.0832e-03, -2.8585e-05, 2.1573e-05, -1.1332e-06),
    11: (-7.9331, -8.2878e-03, 7.9719e-04, -2.8435e-05, 2.4806e-07),
    12: (-4.0841, 4.0676e-03, -1.0176e-03, 9.1439e-05, -2.6786e-06),
    13: (-30.253, 1.8357e-02, -2.1162e-03, 1.1719e-04, -1.2573e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-13")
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
