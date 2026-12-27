"""US10197772B2/embodiment-7: camera lens, 5 elements, 6 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.966, 1.0, (1.603, 60.7)),  # 1
    (4.425, 3.269, None),
    (-2.23, 1.021, (1.639, 23.5)),
    (-3.724, 0.08, None),
    (9.703, 2.928, (1.809, 45.6)),  # 5
    (-14.482, -0.164, None),
    (INF, 2.983, None),  # 7: stop
    (5.239, 3.416, (1.534, 55.9)),
    (-3.153, 0.145, None),
    (-2.487, 1.152, (1.639, 23.5)),  # 10
    (-10.037, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.928, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.77524, 8.7774e-03, 0.0, 0.0, 0.0),
    4: (-0.98799, 5.2125e-03, 0.0, 0.0, 0.0),
    8: (-0.44722, 1.3335e-04, -6.9815e-05, 7.7936e-06, -9.8476e-07),
    9: (-2.8594, 3.2112e-03, -3.5269e-04, 1.2013e-05, 0.0),
    10: (-3.0839, 4.8022e-03, -5.2529e-04, 2.8477e-05, 0.0),
    11: (-49.262, 5.9725e-03, -2.484e-04, 9.3492e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-7")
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
