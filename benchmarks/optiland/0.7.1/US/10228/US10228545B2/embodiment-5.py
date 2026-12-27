"""US10228545B2/embodiment-5: camera lens, 6 elements, 10.513 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.513 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.692, None),  # 1: stop
    (3.877615418, 2.54, (1.565, 58)),
    (-129.3407665, 0.05, None),
    (6.414198, 0.362, (1.661, 20.4)),
    (3.270349432, 0.724, None),  # 5
    (3.533487718, 0.47, (1.514, 56.8)),
    (3.362773927, 2.009, None),
    (-20.82890083, 0.648, (1.607, 26.6)),
    (-4.322997793, 0.103, None),
    (-3.036398475, 0.994, (1.583, 30.2)),  # 10
    (-2.833264921, 0.835, None),
    (-8.727690602, 0.446, (1.583, 30.2)),
    (6.730072799, 0.1, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.82, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2950968, 3.191084e-04, 2.024806e-05, 9.688342e-07, -4.895013e-08),
    3: (47.10492, -4.328776e-05, 1.106594e-04, -9.171343e-06, 2.953369e-07),
    4: (-17.33302, -2.483987e-03, 4.582057e-04, 9.073706e-07, -1.27167e-06),
    5: (0.1624179, -1.312795e-02, 1.94501e-03, -2.180301e-04, 2.144731e-05),
    6: (0.2364643, -1.271476e-02, -2.474456e-04, -9.101017e-06, 1.072091e-05),
    7: (-1.059159, -8.992148e-03, -4.332212e-04, 5.638924e-05, -1.295036e-06),
    8: (49.98634, -5.958413e-03, -1.947507e-03, -4.392291e-05, -6.215995e-06),
    9: (0.8251807, 7.537194e-03, -1.313167e-03, -8.986524e-05, 2.111806e-05),
    10: (-2.212406, 8.926751e-03, -5.782368e-04, -2.346169e-05, 8.099462e-07),
    11: (-3.678905, 7.913123e-04, -2.555557e-04, -5.228826e-05, 3.52989e-06),
    12: (0.1729514, 4.354459e-04, -2.834922e-04, 2.064386e-05, -3.881701e-07),
    13: (-37.52355, -5.26183e-03, 1.981142e-04, -1.17067e-05, 2.117765e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228545B2/embodiment-5")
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
