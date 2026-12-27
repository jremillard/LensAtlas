"""US9857565B2/embodiment-5: camera lens, 7 elements, 3.467 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.467 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.48679141, 1.489, (1.702, 41.15)),  # 1
    (6.419332865, 4.573, None),
    (-19.16655049, 1.301, (1.569, 56.04)),
    (6.394822017, 2.872, None),
    (27.14850752, 10.621, (2.001, 29.13)),  # 5
    (-12.16563316, -0.479, None),
    (INF, 0.557, None),  # 7: stop
    (8.041061479, 5.802, (1.497, 81.61)),
    (-7.174159407, 0.05, None),
    (-7.229347326, 0.899, (2.003, 19.32)),  # 10
    (11.87364179, 0.628, None),
    (16.25714361, 4.191, (1.673, 38.15)),
    (-8.157180507, 0.243, None),
    (10.76452497, 3.08, (1.565, 58)),
    (121.9808181, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.878, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-2.231224, -6.00086e-04, -2.875629e-05, 9.824847e-08, -2.749986e-08),
    15: (37.72126, -8.405217e-04, -3.341627e-05, 6.200547e-07, -7.750928e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857565B2/embodiment-5")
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
