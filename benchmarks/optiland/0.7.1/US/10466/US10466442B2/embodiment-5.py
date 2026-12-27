"""US10466442B2/embodiment-5: telephoto lens, 4 elements, 3.11 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 690.0
STOP = 1
EPD = 3.11 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.017, None),  # 1: stop
    (INF, 0.299, (1.451, 67.8)),
    (INF, 0.017, None),
    (INF, 0.38, (1.508, 64.2)),
    (INF, 0.092, None),  # 5
    (1.038, 0.767, (1.535, 56)),
    (-1.696, 0.194, None),
    (-1.211, 0.288, (1.634, 20.4)),
    (1.396, 0.223, None),
    (0.526, 0.288, (1.634, 20.4)),  # 10
    (0.461, 0.584, None),
    (-2.922, 0.532, (1.634, 20.4)),
    (-0.91, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.78861, 5.3901e-02, 1.1808e-02, 0.0, 0.0, 0.0),
    7: (-25.415, 2.1431e-01, -2.1991e-01, 1.3024e-01, 0.0, 0.0),
    8: (-22.941, 5.6531e-01, -6.2335e-01, 6.4813e-01, 0.0, 0.0),
    9: (1.9982, -8.4112e-01, 3.927e+00, -1.0189e+01, 1.3926e+01, 0.0),
    10: (-3.2627, -2.3848e-01, -6.7927e+00, 1.8259e+01, -2.2727e+01, 0.0),
    11: (-0.33468, -1.6531e+00, -6.5937e+00, 3.5244e+01, -6.8566e+01, 0.0),
    12: (-52.473, -2.2213e-01, 5.5467e-01, -3.6144e-01, 5.262e+00, -7.0839e+00),
    13: (-4.3942, -7.1851e-01, 8.9082e-01, -1.8097e+00, 2.5076e+00, -6.6706e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-5")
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
