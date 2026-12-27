"""US12541079B2/embodiment-2: miniature camera lens, 3 elements, 1.13 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.13 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.011, None),  # 1: stop
    (1.9481, 0.401, (1.641, 19.5)),
    (-1.3494, 0.225, None),
    (-0.3266, 0.22, (1.641, 19.5)),
    (-0.4665, 0.035, None),  # 5
    (0.8306, 0.283, (1.641, 19.5)),
    (1.9397, 0.302, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.31027, -3.2327996e-01, -5.7182939e+00, 5.6811235e+01, -3.6011167e+02, 6.0838131e+02, 0.0, 0.0),
    3: (-1.35649, -8.8511616e-01, -1.3168453e+00, 8.8396106e-01, -4.0705184e+00, -2.3614401e+01, 7.8752194e+01, 0.0),
    4: (-1.0, 9.4953085e-01, 8.0849988e+00, -6.0672033e+01, 1.6850588e+02, -1.025317e+02, -1.017774e+02, 0.0),
    5: (-1.0, -3.1281972e-01, 1.1050942e+01, -5.4024076e+01, 1.3740674e+02, -1.9154647e+02, 1.1652053e+02, 0.0),
    6: (-1.79664, -1.2499733e+00, 9.8977054e+00, -4.9284228e+01, 1.4883313e+02, -2.791685e+02, 2.5406162e+02, -7.6479636e+01),
    7: (-2.64515, -4.4732275e-01, 1.9653659e+00, 3.7819351e+00, -3.923779e+01, 7.2859008e+01, -4.5931253e+01, 4.9181635e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-2")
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
