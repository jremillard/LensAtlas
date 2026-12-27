"""US10466442B2/embodiment-7: telephoto lens, 4 elements, 3.25 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 650.0
STOP = 1
EPD = 3.25 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.015, None),  # 1: stop
    (INF, 0.2, (1.451, 67.8)),
    (INF, 0.015, None),
    (INF, 0.2, (1.508, 64.2)),
    (INF, 0.08, None),  # 5
    (1.135, 0.8, (1.553, 37.4)),
    (-1.001, 0.104, None),
    (-0.933, 0.544, (1.641, 19.5)),
    (1.297, 0.133, None),
    (0.459, 0.25, (1.641, 19.5)),  # 10
    (0.395, 0.76, None),
    (-5.908, 0.509, (1.604, 36.3)),
    (-0.981, 0.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.16871, -2.4569e-02, -4.5758e-02, 3.2996e-02, -1.4079e-01, 6.0571e-02),
    7: (-14.072, 2.9729e-01, -4.5765e-01, 2.0886e-01, 4.0805e-01, -3.5707e-01),
    8: (-17.269, 6.1961e-01, -1.1603e+00, 1.7995e+00, -7.7663e-01, 0.0),
    9: (2.7212, -1.4045e+00, 4.9087e+00, -1.3111e+01, 1.9773e+01, 0.0),
    10: (-3.2748, 2.3407e-01, -1.2495e+01, 4.2121e+01, -5.0937e+01, 0.0),
    11: (-0.50369, -1.9303e+00, -1.1503e+01, 6.5806e+01, -1.4202e+02, 0.0),
    12: (-0.45421, 1.2182e-01, -1.2631e-01, 1.7378e+00, -9.07e-01, -2.2676e-01),
    13: (-2.2334, -2.3588e-01, -1.0495e-01, 1.216e+00, -3.0406e+00, 5.0434e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
