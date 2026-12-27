"""US10338355B2/embodiment-1: miniature camera lens, 3 elements, 1.87 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.87 / 2.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.601, 0.62, (1.567, 30.2)),  # 1
    (-2.379, -0.039, None),
    (INF, 0.551, None),  # 3: stop
    (-0.644, 0.296, (1.635, 20.4)),
    (-0.48, 0.035, None),  # 5
    (2.258, 0.421, (1.635, 20.4)),
    (0.763, 0.5, None),
    (INF, 0.21, (1.509, 64.2)),
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.2356, -1.851e-01, -5.1506e-02, -5.6881e-01, 6.0148e-01, 0.0, 0.0, 0.0),
    2: (4.607, -4.9539e-01, 3.6995e+00, -2.1811e+01, 4.9523e+01, 0.0, 0.0, 0.0),
    4: (-6.98, -2.657e+00, 5.7899e+00, -3.3254e+01, 4.0216e+02, -1.3893e+03, 1.503e+03, 0.0),
    5: (-8.5532, -6.1467e+00, 4.6923e+01, -2.5934e+02, 8.714e+02, -1.4452e+03, 9.1666e+02, -2.2556e+00),
    6: (-20.716, -6.7233e-01, 2.9635e+00, -7.535e+00, 1.2806e+01, -1.3791e+01, 8.4612e+00, 0.0),
    7: (-8.6803, -2.5359e-01, 2.0425e-01, 3.1201e-01, -1.0616e+00, 1.1679e+00, -5.6373e-01, 9.5664e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10338355B2/embodiment-1")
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
