"""US8345358B2/embodiment-2: miniature camera lens, 5 elements, 5.06 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.06 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.9004, 0.5, (1.544, 55.9)),  # 1
    (1.60289, 2.584, None),
    (4.4743, 0.719, (1.544, 55.9)),
    (27.027, 0.063, None),
    (INF, 0.0, None),  # 5: stop
    (5.881, 2.861, (1.62, 60.3)),
    (-5.881, 0.249, None),
    (-32.2581, 0.4, (1.634, 23.8)),
    (3.3545, 0.22, None),
    (5.0118, 1.021, (1.544, 55.9)),  # 10
    (-8.0911, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.919767, 7.9321e-04, -1.11658e-03, 1.38186e-04, -6.70122e-06, 0.0, 0.0),
    2: (-0.914913, 1.97695e-02, -1.01271e-03, 4.77678e-04, -3.06769e-05, 0.0, 0.0),
    3: (0.0, 1.78951e-03, 1.84376e-03, -9.11364e-04, 1.83308e-04, 0.0, 0.0),
    4: (-99.0, -2.58009e-03, 2.6528e-03, -1.34106e-03, 2.63586e-04, 0.0, 0.0),
    8: (99.0, -3.78139e-02, 7.89218e-03, -1.07829e-03, -4.02626e-06, 3.89571e-06, -3.16608e-06),
    9: (-10.5548, -8.05331e-03, 1.25618e-03, 3.59354e-04, -8.84571e-05, 0.0, 0.0),
    10: (-8.78235, 8.56318e-03, 2.06395e-04, -1.76958e-04, 2.91877e-05, 0.0, 0.0),
    11: (-99.0, -9.80453e-03, 8.43274e-03, -1.67425e-03, 1.41778e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-2")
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
