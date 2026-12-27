"""US9581789B2/embodiment-4: miniature camera lens, 5 elements, 5.48 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.48 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.387, 0.774, (1.544, 55.9)),  # 1
    (-27.828, 0.034, None),
    (INF, 0.016, None),  # 3: stop
    (-35.038, 0.323, (1.614, 25.6)),
    (2.754, 0.28, None),  # 5
    (-20.483, 0.464, (1.639, 23.5)),
    (-7.038, 0.057, None),
    (-5.608, 0.365, (1.544, 55.9)),
    (-59.962, 1.298, None),
    (-3.233, 0.495, (1.535, 55.7)),  # 10
    (322.581, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.487, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.8268, 2.5554e-01, -2.4998e-01, 2.447e-01, -1.9673e-01, 9.1278e-02, -2.794e-02),
    2: (20.602, -1.0331e-01, 1.2131e-01, -3.717e-02, -8.0838e-02, 5.2985e-02, -8.4554e-03),
    4: (90.0, -1.8093e-02, 1.6349e-01, 6.105e-01, -2.5532e+00, 3.5334e+00, -1.7262e+00),
    5: (0.517, 1.4035e-01, 8.7522e-02, 1.3062e+00, -5.0483e+00, 9.2901e+00, -6.1258e+00),
    6: (90.0, -1.4253e-01, 3.1663e-01, -3.2651e-01, 7.8441e-01, -5.3604e-01, 0.0),
    7: (-0.29484, -3.6938e-01, 1.4572e+00, -3.627e+00, 4.863e+00, -2.4713e+00, 0.0),
    8: (-58.665, -1.722e-01, 1.1366e+00, -2.7395e+00, 1.7421e+00, 1.6822e+00, -1.8368e+00),
    9: (-90.0, 1.5629e-01, 1.8766e-01, -9.4301e-01, 1.1954e+00, -6.7128e-01, 1.4451e-01),
    10: (-55.91, -2.1463e-01, 1.7268e-01, -5.5252e-02, 1.1542e-03, -1.874e-03, 1.1581e-03),
    11: (-75.487, -9.8513e-02, 2.6127e-02, 1.2463e-02, -9.8563e-03, 1.8562e-03, -1.0129e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-4")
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
