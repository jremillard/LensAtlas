"""US8736984B1/embodiment-3: miniature camera lens, 5 elements, 2.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.3 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.137, None),  # 1: stop
    (1.039, 0.392, (1.535, 55.7)),
    (4.389, 0.193, None),
    (3.579, 0.24, (1.64, 23.3)),
    (1.366, 0.15, None),  # 5
    (88.229, 0.552, (1.574, 37.2)),
    (-0.56, 0.033, None),
    (-0.459, 0.2, (1.64, 23.3)),
    (-0.628, 0.096, None),
    (1.626, 0.3, (1.583, 30.2)),  # 10
    (0.57, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12141, -2.722e-03, 3.2053e-01, -2.516e+00, 9.2329e+00, -1.5899e+01, -1.4301e+00, 0.0),
    3: (49.993, -2.6837e-01, -2.8432e-01, -7.6066e-01, -1.2268e+00, -8.8057e+00, -4.2028e+00, -3.5523e+01),
    4: (36.063, -1.0048e+00, -9.7577e-01, 1.5652e+00, -1.1527e+01, -6.3945e-01, -3.1412e-01, 0.0),
    5: (-9.6466, -1.8407e-01, -3.8202e-01, -9.9083e-01, 9.5252e+00, -3.0331e+01, 2.8245e+01, 0.0),
    6: (50.0, 1.7927e-02, -8.3856e-01, 4.7984e+00, -6.5062e+00, -1.2641e+01, 4.066e+01, 0.0),
    7: (-2.8641, 1.1773e-01, -9.9172e-01, 2.7677e+00, -5.0681e+00, 6.0736e+00, -2.5627e+00, 1.7914e+01),
    8: (-3.2474, 6.6901e-01, -1.1498e+00, 4.5827e+00, -1.8083e+01, 3.6775e+01, -3.9857e+01, -6.3077e-01),
    9: (-5.3355, -9.7207e-02, 1.9872e+00, -5.4583e+00, 8.816e+00, -8.2354e+00, 3.819e+00, -6.7494e-01),
    10: (-2.1787, -1.5887e+00, 3.8896e+00, -7.85e+00, 1.098e+01, -8.9628e+00, 3.8446e+00, 0.0),
    11: (-5.3413, -6.4899e-01, 1.2388e+00, -1.9676e+00, 2.0619e+00, -1.3318e+00, 4.7638e-01, -7.1422e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736984B1/embodiment-3")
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
