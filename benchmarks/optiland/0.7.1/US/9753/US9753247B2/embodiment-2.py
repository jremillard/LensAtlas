"""US9753247B2/embodiment-2: miniature camera lens, 4 elements, 3.33 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.33 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.035, None),  # 1: stop
    (2.391, 0.445, (1.544, 55.9)),
    (-3.826, 0.761, None),
    (-0.578, 0.3, (1.65, 21.4)),
    (-1.023, 0.085, None),  # 5
    (1.419, 0.64, (1.544, 55.9)),
    (19.876, 0.39, None),
    (-22.842, 0.825, (1.544, 55.9)),
    (4.557, 0.45, None),
    (INF, 0.353, (1.517, 64.2)),  # 10
    (INF, 0.187, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.831, -9.1958e-02, -2.0736e-01, 4.8865e-02, -5.7691e-01, 0.0, 0.0, 0.0),
    3: (13.452, -1.802e-01, -1.2392e-01, 5.44e-02, -2.0307e-01, 0.0, 0.0, 0.0),
    4: (-2.6999, -3.934e-01, 4.9432e-01, 1.8765e+00, -1.8298e+00, -4.9749e+00, 9.3283e+00, -4.3958e+00),
    5: (-1.1705, 1.6465e-02, 2.3061e-01, 2.4603e-01, 6.8464e-02, -2.6405e-01, -2.5309e-01, 2.7421e-01),
    6: (-13.342, 1.8317e-02, 2.5586e-03, -1.7708e-03, -5.0861e-04, 1.8126e-04, 1.0953e-04, -4.055e-05),
    7: (0.96989, 2.6548e-02, 4.0862e-03, -6.9743e-04, -1.7939e-04, -3.7024e-05, -8.3441e-06, 3.7835e-06),
    8: (47.572, -2.427e-02, 1.1716e-02, 8.4828e-04, -1.8034e-04, -8.2874e-05, -1.4313e-05, 4.92e-06),
    9: (0.51892, -5.5907e-02, 1.1338e-03, 1.2024e-03, -2.6761e-04, 2.5611e-06, 1.1215e-05, -1.9098e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-2")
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
