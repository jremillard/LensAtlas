"""US8576496B2/embodiment-1: camera lens, 2 elements, 2.79 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.79 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.069, None),  # 1: stop
    (1.34, 0.655, (1.544, 55.9)),
    (-13.281, 0.699, None),
    (-6.681, 1.08, (1.64, 23.3)),
    (5.3832, 0.125, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.11591, -1.6308e-01, 1.427e+00, -1.1228e+01, 3.8473e+01, -5.2707e+01, 0.0),
    3: (69.423, -1.4275e-01, -2.2112e-01, -4.6808e-01, 1.01e+00, -1.8597e+00, 0.0),
    4: (90.0, -3.4817e-01, -8.109e-01, 8.3358e+00, -4.692e+01, 1.1271e+02, -1.0848e+02),
    5: (-30.585, -1.1441e-01, 1.0362e-01, -1.9161e-01, 1.6215e-01, -6.9475e-02, 1.1739e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-1")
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
