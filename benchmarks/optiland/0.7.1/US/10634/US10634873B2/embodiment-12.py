"""US10634873B2/embodiment-12: infrared lens, 4 elements, 1.03 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.03 / 1.5

ROWS = [  # radius, thickness, index at the wavelength
    (1.422, 0.846, 1.618),  # 1
    (0.765, 0.222, None),
    (INF, 0.049, None),  # 3: stop
    (-7.695, 0.56, 1.618),
    (-0.466, 0.135, None),  # 5
    (-0.271, 0.353, 1.634),
    (-0.776, 0.03, None),
    (0.51, 0.759, 1.535),
    (-8.998, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.4869, 4.2236e-01, -2.7562e-01, 2.505e-01, 0.0, 0.0, 0.0, 0.0),
    2: (-0.47587, 5.9226e-01, 4.2114e+00, -2.3869e+01, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, -1.4291e+00, 1.4924e+01, -2.7186e+02, 1.1921e+03, 0.0, 0.0, 0.0),
    5: (-0.74153, 1.6574e+00, -1.1222e+01, 4.5152e+01, -7.4246e+01, -1.0727e+02, 3.4937e+02, 0.0),
    6: (-2.5394, 4.5493e-01, -1.7076e+01, 1.0074e+02, -2.4822e+02, 3.0275e+02, -1.5186e+02, 0.0),
    7: (-0.45848, -2.231e-01, 5.2812e-01, -1.0538e+01, 4.2676e+01, -6.4731e+01, 3.6523e+01, 0.0),
    8: (-5.3201, 5.9458e-01, -2.3503e+00, 3.6851e+00, -2.6567e+00, 7.2622e-01, 0.0, 0.0),
    9: (35.645, 6.105e-01, -1.1581e+00, -2.1566e+00, 9.2076e+00, -1.1452e+01, 6.2329e+00, -1.2626e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10634873B2/embodiment-12")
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
            material=IdealMaterial(glass) if glass else "air",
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
