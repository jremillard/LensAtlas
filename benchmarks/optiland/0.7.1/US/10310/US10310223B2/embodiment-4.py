"""US10310223B2/embodiment-4: miniature camera lens, 6 elements, 8.61 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.61 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.703, None),  # 1: stop
    (3.395, 2.3, (1.544, 55.9)),
    (80.347, 0.34, None),
    (46.512, 0.459, (1.544, 55.9)),
    (-7.885, 0.1, None),  # 5
    (6.77, 0.616, (1.66, 20.4)),
    (2.045, 0.627, None),
    (69.706, 2.6, (1.639, 23.3)),
    (-16.624, 0.06, None),
    (13.914, 1.06, (1.544, 55.9)),  # 10
    (5.635, 0.088, None),
    (2.676, 0.581, (1.515, 56.5)),
    (2.765, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.712, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.046989, -1.9272e-04, 5.078e-05, -1.7062e-05, 3.0222e-06, -3.7389e-07, 0.0, 0.0),
    3: (-90.0, -5.1585e-03, 4.104e-03, -1.4531e-03, 3.1167e-04, -2.985e-05, 0.0, 0.0),
    4: (90.0, -1.3431e-02, 1.6429e-02, -8.3945e-03, 2.5639e-03, -3.6479e-04, 1.9873e-05, 0.0),
    5: (-23.427, 1.9e-02, -7.8883e-03, 2.4296e-03, -9.6718e-04, 3.9084e-04, -5.0488e-05, 0.0),
    6: (-55.637, 1.4854e-02, -2.3171e-02, 9.8004e-03, -3.2311e-03, 7.7916e-04, -8.6036e-05, 0.0),
    7: (-1.1073, -2.6999e-02, 7.734e-03, -2.9567e-03, 8.8252e-04, -9.8879e-05, 0.0, 0.0),
    8: (65.344, 5.6613e-03, 2.1365e-03, -4.9661e-04, -3.7982e-05, 1.8855e-05, 0.0, 0.0),
    9: (-17.24, -3.8398e-02, 3.3502e-02, -1.6261e-02, 4.6229e-03, -7.8719e-04, 7.3904e-05, -2.8373e-06),
    10: (22.123, -4.0049e-02, 2.6663e-02, -1.1134e-02, 2.2282e-03, -2.4267e-04, 1.3002e-05, -7.3115e-08),
    11: (-11.969, -2.9595e-02, 1.5153e-02, -2.359e-03, -2.8799e-04, 1.388e-04, -1.6931e-05, 7.1414e-07),
    12: (-3.8857, -8.4729e-02, 3.2236e-02, -7.0223e-03, 9.3553e-04, -7.1733e-05, 2.9228e-06, -5.773e-08),
    13: (-4.3803, -5.3584e-02, 1.4781e-02, -3.2426e-03, 4.2088e-04, -3.0191e-05, 2.0335e-06, -1.1026e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-4")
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
