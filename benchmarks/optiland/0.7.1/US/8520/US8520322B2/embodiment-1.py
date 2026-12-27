"""US8520322B2/embodiment-1: camera lens, 5 elements, 17.15 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 17.15 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.1436, 2.6, (1.583, 30.2)),  # 1
    (5.3332, 1.102, None),
    (37.3795, 0.787, (1.514, 56.8)),
    (-99.9985, 0.378, None),
    (INF, 0.199, None),  # 5: stop
    (35.903, 3.073, (1.772, 49.6)),
    (-4.496, 0.01, None),
    (-4.496, 2.272, (1.847, 23.8)),
    (-7.503, 3.164, None),
    (-4.946, 0.9, (1.487, 70.4)),  # 10
    (-38.642, 4.0, None),
    (INF, 0.7, (1.516, 64.1)),
    (INF, 3.619, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0867676, 3.14455e-05, 5.02475e-06, -1.26917e-07, 0.0),
    2: (1.59858, 2.00518e-04, 9.33922e-05, -9.98597e-06, 2.07407e-06),
    3: (-26.849, -2.64671e-03, -1.43816e-04, 1.46857e-06, -2.94437e-06),
    4: (-11.1994, -3.85852e-03, -1.90894e-04, -1.32703e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8520322B2/embodiment-1")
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
