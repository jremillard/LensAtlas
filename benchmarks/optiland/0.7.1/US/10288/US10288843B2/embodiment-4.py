"""US10288843B2/embodiment-4: camera lens, 5 elements, 2.804 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.804 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.6619718, 5.124, (2.001, 29.13)),  # 1
    (9.733754398, 4.21, None),
    (-105.7888316, 1.478, (1.618, 49.82)),
    (6.847276186, 2.421, None),
    (38.05852173, 24.196, (1.661, 20.4)),  # 5
    (-22.1083894, 0.346, None),
    (INF, -0.296, None),  # 7: stop
    (4.344989043, 4.4, (1.497, 81.61)),
    (-7.012046028, 0.05, None),
    (-14.29228301, 0.3, (1.661, 20.4)),  # 10
    (12.81036036, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 5.921, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-15.79518, -2.183175e-05, -1.78343e-07, -6.399949e-09, 5.123026e-10),
    6: (-14.94154, -1.844424e-05, 8.505837e-06, 4.182709e-06, 1.065652e-07),
    10: (20.28769, -3.421904e-03, 4.384853e-04, -4.955045e-05, 2.587485e-06),
    11: (-44.91375, 1.618531e-03, 2.530162e-04, -1.699876e-05, 2.289773e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288843B2/embodiment-4")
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
