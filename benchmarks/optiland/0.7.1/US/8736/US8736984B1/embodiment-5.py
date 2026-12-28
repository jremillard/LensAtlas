"""US8736984B1/embodiment-5: miniature camera lens, 5 elements, 2.69 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.69 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.335, 0.442, (1.544, 55.9)),  # 1
    (17.407, 0.074, None),
    (INF, 0.093, None),  # 3: stop
    (2.376, 0.22, (1.64, 23.3)),
    (1.107, 0.113, None),  # 5
    (3.084, 0.541, (1.544, 55.9)),
    (-1.238, 0.141, None),
    (-0.966, 0.36, (1.64, 23.3)),
    (-1.229, 0.126, None),
    (7.272, 0.551, (1.544, 55.9)),  # 10
    (1.037, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.37117, -1.2314e-02, 3.6489e-02, 5.4296e-02, -1.2933e-01, 4.9301e-01, -7.1684e-01, 0.0),
    2: (-53.035, -1.7358e-01, 7.9441e-01, -1.668e+00, 2.0857e+00, -4.0436e+00, 5.309e+00, 0.0),
    4: (-80.205, -2.6986e-01, -1.6659e+00, 1.0381e+01, -1.6659e+01, -7.0086e+01, 1.936e+02, 0.0),
    5: (-8.1337, -4.1368e-01, 7.2117e-01, -4.252e-01, 2.5484e+00, -1.6687e+01, 2.8639e+01, 0.0),
    6: (11.801, -2.9584e-01, 1.841e-01, -6.5961e-01, 6.9006e+00, -1.548e+00, 1.5864e+01, -6.3652e+00),
    7: (0.26922, -1.1855e-01, -6.061e-01, 1.0291e+00, -7.7548e-01, 9.0578e-01, -3.098e-01, 0.0),
    8: (-0.26842, 1.8343e-01, -1.5809e+00, 3.8848e+00, -5.4758e+00, 1.0735e+00, 5.5965e+00, -4.9032e+00),
    9: (-0.7326, -3.1414e-01, 9.4158e-01, -1.7772e+00, 2.0374e+00, -1.4172e+00, -9.2227e-01, 1.6034e+00),
    10: (-53.048, -1.4638e+00, 2.1267e+00, -2.6721e+00, 1.6052e+00, -1.1513e+00, 9.2937e-01, -1.7254e+00),
    11: (-6.8779, -4.4744e-01, 5.7397e-01, -6.0491e-01, 4.1476e-01, -1.8434e-01, 4.6499e-02, 4.788e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736984B1/embodiment-5")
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
