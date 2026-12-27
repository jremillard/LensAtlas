"""US9030760B2/embodiment-8: miniature camera lens, 4 elements, 1.61 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.61 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (0.932, 0.28, (1.544, 55.9)),
    (2.204, 0.108, None),
    (1.965, 0.2, (1.639, 23.5)),
    (1.133, 0.128, None),  # 5
    (23.156, 0.506, (1.514, 56.8)),
    (-0.328, 0.044, None),
    (-5.787, 0.2, (1.535, 55.7)),
    (0.41, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),  # 10
    (INF, 0.251, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22491, -1.5597e-01, 1.0116e-01, -4.0046e+00, 9.0551e+00, -1.8636e+03, 2.7761e+04, -1.1216e+05),
    3: (-90.0, -1.3493e-01, -1.7198e+01, 2.5236e+02, -2.6601e+03, 1.4747e+04, -3.4502e+04, 8.8851e+03),
    4: (-11.827, -2.4231e+00, -1.1817e+00, -2.6506e+01, 5.5382e+01, 2.5221e+02, 7.8574e+03, -3.821e+04),
    5: (-1.1652, -1.4564e+00, 3.5962e+00, -3.5568e+01, 1.7556e+02, -2.8002e+02, -2.6347e+02, 9.311e+02),
    6: (90.0, -4.5659e-01, 1.5833e+01, -1.4347e+02, 8.0166e+02, -2.6938e+03, 4.9293e+03, -3.8117e+03),
    7: (-4.7148, -3.3303e+00, 3.3432e+01, -2.18e+02, 8.7567e+02, -1.8849e+03, 2.0133e+03, -8.4543e+02),
    8: (33.565, 9.2147e-01, -1.0301e+01, 3.904e+01, -8.0498e+01, 9.949e+01, -6.7752e+01, 1.9097e+01),
    9: (-6.7286, -4.2857e-01, -2.0615e-01, 1.4115e+00, -1.6911e+00, 2.0971e-01, 8.5157e-01, -4.0528e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030760B2/embodiment-8")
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
