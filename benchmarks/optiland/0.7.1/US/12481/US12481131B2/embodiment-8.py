"""US12481131B2/embodiment-8: wide-angle lens, 8 elements, 4.11 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.11 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.66, 1.0, (1.618, 63.3)),  # 1
    (3.85, 3.959, None),
    (-11.93, 1.717, (1.487, 70.2)),
    (-16.05, 1.724, None),
    (-5.96, 2.341, (1.618, 63.3)),  # 5
    (-7.36, 0.678, None),
    (INF, -0.578, None),  # 7: stop
    (6.03, 1.524, (1.618, 63.3)),
    (23.95, 0.005, (1.514, 38.8)),
    (23.95, 0.6, (1.959, 17.5)),  # 10
    (13.26, 0.569, None),
    (5.66, 1.912, (1.729, 54.7)),
    (42.12, 0.959, None),
    (14.48, 1.54, (1.85, 30)),
    (-7.56, 0.05, None),  # 15
    (-10.01, 0.7, (1.946, 17.9)),
    (11.16, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 3.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-24.2386, -1.839648e-03, -5.6256626e-05, -3.4513996e-05, 6.5818113e-06, -2.624365e-07),
    15: (-1.96698, 2.73974e-04, -2.9012243e-05, -4.9014534e-06, 2.9694918e-06, -6.0712146e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12481131B2/embodiment-8")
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
