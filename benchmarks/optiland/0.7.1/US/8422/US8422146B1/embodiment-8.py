"""US8422146B1/embodiment-8: miniature camera lens, 4 elements, 2.18 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.18 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.2112, 0.394, (1.544, 55.9)),
    (-15.2411, 0.211, None),
    (-2.86756, 0.25, (1.64, 23.3)),
    (8.5477, 0.192, None),  # 5
    (-2.29365, 0.548, (1.544, 55.9)),
    (-0.46809, 0.1, None),
    (-99.3158, 0.3, (1.544, 55.9)),
    (0.56855, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.453302, -3.19143e-02, -7.21294e-01, 4.00153e+00, -1.56728e+01, -2.51885e+00, -3.18611e-02, 0.0),
    3: (-12.5939, -3.45097e-01, -1.26079e+00, 1.36608e+00, -4.96512e+00, -3.52856e-01, -8.49511e+00, 0.0),
    4: (10.1343, -5.20527e-01, -2.12019e+00, 1.45118e+00, 8.58752e+00, -1.36323e+00, 0.0, 0.0),
    5: (-1.0, -1.22136e-02, -6.76718e-01, -1.26351e+00, 6.25174e+00, -3.79937e+00, 0.0, 0.0),
    6: (1.50091, 1.63334e-01, 3.98815e-01, 1.75515e+00, -1.35372e+01, 2.70638e+01, -1.5223e+01, -3.66533e+00),
    7: (-3.1522, -5.91292e-01, 1.20848e+00, -9.45887e-01, 9.66313e-01, 1.51969e+00, -1.42172e+00, -9.43446e-01),
    8: (-1.0, -1.66797e-01, -4.37171e-02, 2.88498e-01, -1.62476e-01, -2.47874e-03, 2.38101e-02, -4.86871e-03),
    9: (-6.61295, -3.15247e-01, 3.30492e-01, -3.22534e-01, 2.20748e-01, -9.35003e-02, 2.07768e-02, -1.5839e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-8")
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
