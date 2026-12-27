"""US9019635B2/embodiment-9: miniature camera lens, 6 elements, 4.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.95 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.34, None),  # 1: stop
    (1.721, 0.794, (1.535, 56.3)),
    (40.444, 0.12, None),
    (-19.579, 0.25, (1.639, 23.5)),
    (4.699, 0.438, None),  # 5
    (12.458, 0.441, (1.614, 25.6)),
    (-3.784, 0.1, None),
    (-1.687, 0.32, (1.633, 23.4)),
    (-3.704, 0.334, None),
    (-8.396, 0.833, (1.544, 55.9)),  # 10
    (-1.544, 0.55, None),
    (-1.856, 0.45, (1.53, 55.8)),
    (5.066, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.423, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.17527, -1.9226e-03, 5.1729e-04, 7.196e-03, -2.047e-02, 2.0485e-02, -7.98e-03),
    3: (9.0917, -2.687e-02, 3.6279e-02, -4.7819e-03, -3.9456e-02, 3.6368e-02, -1.4103e-02),
    4: (20.0, -4.8821e-02, 1.2475e-01, -9.8081e-02, 1.8316e-02, 2.3518e-02, -1.3892e-02),
    5: (-3.6959, -1.8463e-02, 8.8712e-02, -5.1957e-02, 2.1793e-02, -1.1167e-02, 1.3876e-02),
    6: (-1.0, -9.0613e-02, -5.9185e-02, 2.8218e-04, -3.282e-03, -2.2198e-02, 2.6078e-02),
    7: (-1.0, 1.0468e-02, -7.5926e-02, 2.0272e-02, -1.4106e-03, -4.0661e-03, 4.4784e-03),
    8: (-1.2279, 2.2721e-01, -1.7071e-01, 1.3401e-01, -7.7733e-02, 2.4945e-02, -3.5831e-03),
    9: (-10.488, 9.9385e-02, -7.0014e-02, 4.5201e-02, -2.0248e-02, 4.7187e-03, -4.3977e-04),
    10: (-1.0, -6.0878e-02, 3.876e-02, -1.6047e-02, 3.6133e-03, -9.0393e-05, -4.8627e-05),
    11: (-2.2903, -1.4136e-02, 5.9246e-04, 1.0158e-02, -4.319e-03, 7.5414e-04, -5.0379e-05),
    12: (-5.5607, -2.1517e-02, 7.669e-03, -8.7212e-04, 1.7404e-05, 5.3574e-06, -3.8825e-07),
    13: (-4.855, -2.9606e-02, 4.887e-03, -7.5712e-04, 7.6018e-05, -5.4688e-06, 1.8116e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9019635B2/embodiment-9")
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
