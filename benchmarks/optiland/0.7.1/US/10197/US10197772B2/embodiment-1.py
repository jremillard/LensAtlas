"""US10197772B2/embodiment-1: camera lens, 5 elements, 5.19 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.19 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.278, 1.0, (1.603, 60.7)),  # 1
    (4.848, 8.015, None),
    (-3.912, 1.531, (1.534, 55.9)),
    (-3.804, 0.333, None),
    (INF, -0.253, None),  # 5: stop
    (11.276, 2.015, (1.603, 60.7)),
    (-63.882, 2.612, None),
    (8.109, 3.306, (1.534, 55.9)),
    (-2.537, 0.166, None),
    (-2.068, 1.172, (1.639, 23.5)),  # 10
    (-7.651, 2.0, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.856, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.29378, 2.594e-03, 1.4973e-04, 0.0, 0.0),
    4: (-0.91087, 1.3391e-03, 5.5625e-05, 0.0, 0.0),
    8: (2.189, 3.0694e-03, -2.0427e-04, 1.1181e-05, -8.0367e-07),
    9: (-6.8122, 6.4202e-04, -1.8832e-04, 1.4197e-05, -4.7856e-07),
    10: (-5.187, 1.9672e-03, -1.9953e-05, 1.6046e-06, 2.2399e-07),
    11: (-41.064, 6.5788e-03, -4.5596e-05, 3.2842e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-1")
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
