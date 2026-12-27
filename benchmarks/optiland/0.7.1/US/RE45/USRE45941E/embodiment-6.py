"""USRE45941E/embodiment-6: miniature camera lens, 5 elements, 4.986 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.986 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.084, 0.604, (1.5311, 56)),  # 1: stop
    (-21.296, 0.222, None),
    (-3.958, 0.3, (1.6142, 25.58)),
    (13.768, 0.323, None),
    (3.075, 0.497, (1.5311, 56)),  # 5
    (4.139, 0.624, None),
    (-2.412, 0.87, (1.5247, 56.26)),
    (-1.484, 0.208, None),
    (3.407, 0.955, (1.5247, 56.26)),
    (1.561, 0.802, None),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.674, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.168, -6.789e-03, 2.618e-04, -1.386e-02, 3.682e-03, -9.711e-03, 4.535e-03, -2.955e-03),
    2: (0.0, 1.842e-02, -2.358e-02, -1.51e-02, -1.166e-02, 3.03e-03, 0.0, 0.0),
    3: (-1.423, 1.465e-01, -1.117e-01, 5.082e-02, -1.681e-02, -1.391e-02, 1.334e-02, 0.0),
    4: (0.0, 9.611e-02, -4.021e-02, 1.153e-02, 1.421e-02, -1.461e-02, 5.55e-03, 0.0),
    5: (-11.809, -4.518e-02, -5.504e-03, -2.914e-03, 2.385e-03, 0.0, 0.0, 0.0),
    6: (0.275, -4.104e-02, -3.503e-03, -5.896e-05, 6.932e-04, 0.0, 0.0, 0.0),
    7: (-0.378, 5.684e-02, -4.751e-02, 2.584e-02, -7.29e-03, 9.508e-04, 0.0, 0.0),
    8: (-0.649, 3.092e-02, -6.249e-03, -1.018e-03, 1.379e-03, -1.373e-04, 0.0, 0.0),
    9: (-5.62, -6.971e-02, 1.55e-02, -1.986e-03, 4.363e-05, 2.079e-05, -1.571e-06, -1.765e-08),
    10: (-4.276, -4.447e-02, 1.07e-02, -2.036e-03, 2.489e-04, -1.996e-05, 1e-06, -2.448e-08),
    12: (0.00303, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE45941E/embodiment-6")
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
