"""US10437017B2/embodiment-8: miniature camera lens, 6 elements, 4.99 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.99 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.345, None),  # 1: stop
    (1.445, 1.01, (1.534, 55.9)),
    (-8.763, 0.01, (1.485, 53.2)),
    (-8.763, 0.23, (1.584, 28.2)),
    (2.931, 0.414, None),  # 5
    (-4.61, 0.393, (1.671, 19.5)),
    (-5.031, 0.59, None),
    (2.865, 0.456, (1.511, 56.8)),
    (1.927, 0.33, None),
    (8.944, 0.915, (1.566, 37.6)),  # 10
    (5.865, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.338, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32633, 1.1595e-02, 1.8786e-02, -1.4645e-02, 1.328e-02, -1.2572e-03, 0.0, 0.0),
    3: (77.81, -1.3867e-01, 5.5822e-01, -8.4258e-01, 7.0409e-01, -2.3855e-01, 0.0, 0.0),
    4: (77.81, -1.3867e-01, 5.5822e-01, -8.4258e-01, 7.0409e-01, -2.3855e-01, 0.0, 0.0),
    5: (-3.1686, 5.9982e-04, 2.8889e-01, -9.4797e-01, 2.0198e+00, -2.1965e+00, 1.006e+00, 0.0),
    6: (-36.826, -1.9614e-01, 1.477e-01, -3.0739e-01, 5.4767e-01, -4.7872e-01, 1.4821e-01, 0.0),
    7: (16.879, -1.3974e-01, 1.9681e-01, -2.9839e-01, 4.044e-01, -2.5432e-01, 6.799e-02, 0.0),
    8: (0.65571, -2.6208e-01, 1.1002e-01, -8.9646e-02, 6.6852e-02, -2.577e-02, 4.9899e-03, -4.0103e-04),
    9: (-9.4698, -1.1483e-01, 1.0689e-02, 6.1318e-03, -4.663e-03, 2.2593e-03, -5.6223e-04, 5.0458e-05),
    10: (15.003, -1.2369e-01, 4.8155e-02, -1.315e-02, 2.4441e-03, -2.0712e-04, -1.093e-05, 2.2871e-06),
    11: (0.18188, -8.1893e-02, 1.7395e-02, 2.9944e-03, -2.8515e-03, 7.0637e-04, -8.0471e-05, 3.6547e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 3: 4, 4: 6, 5: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-8")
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
