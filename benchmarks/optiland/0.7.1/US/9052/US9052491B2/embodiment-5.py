"""US9052491B2/embodiment-5: miniature camera lens, 5 elements, 3.81 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.427, None),  # 1: stop
    (1.33, 0.671, (1.544, 55.9)),
    (5.757, 0.035, None),
    (9.951, 0.24, (1.64, 23.3)),
    (3.64, 0.396, None),  # 5
    (-12.181, 0.412, (1.64, 23.3)),
    (-10.204, 0.436, None),
    (-3.335, 0.279, (1.64, 23.3)),
    (-4.364, 0.05, None),
    (2.118, 0.942, (1.535, 55.7)),  # 10
    (1.625, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11416, -1.0979e-02, 9.7823e-02, -2.4707e-01, 3.1149e-01, -1.7129e-01, 0.0, 0.0),
    3: (-58.953, -2.2292e-01, 2.439e-01, 2.3006e-01, -8.1408e-01, 6.7843e-01, -1.9755e-01, 0.0),
    4: (-9.7797, -2.7402e-01, 5.3913e-01, -2.2238e-01, -2.7768e-01, 3.2828e-01, -4.9743e-02, 0.0),
    5: (5.3714, -4.6631e-02, 4.1085e-01, -9.4177e-01, 2.444e+00, -3.5046e+00, 2.183e+00, 0.0),
    6: (49.961, -9.9642e-02, -1.7866e-01, -1.8505e-01, 2.2319e+00, -5.3944e+00, 5.5891e+00, -2.1932e+00),
    7: (-50.0, -2.9254e-02, -2.7109e-01, 3.1653e-01, -9.6114e-02, -1.3844e-01, 1.5024e-01, -3.955e-02),
    8: (-35.3, 4.4471e-01, -7.1216e-01, 4.9087e-01, -1.4305e-01, -5.9019e-02, 5.1749e-02, -9.3977e-03),
    9: (-0.80309, 3.8249e-01, -4.8748e-01, 3.3457e-01, -1.5823e-01, 4.8308e-02, -8.0959e-03, 5.4659e-04),
    10: (-0.99492, -2.9245e-01, 1.2653e-01, -2.4314e-02, 1.0199e-03, 3.9274e-04, -6.2736e-05, 2.6935e-06),
    11: (-6.0121, -9.7686e-02, 4.1954e-02, -1.6855e-02, 4.5323e-03, -7.4884e-04, 6.8996e-05, -2.662e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9052491B2/embodiment-5")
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
