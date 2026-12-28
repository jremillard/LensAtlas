"""US9442274B2/embodiment-4: miniature camera lens, 6 elements, 3.73 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.173, 0.495, (1.544, 55.9)),  # 1
    (-11.656, 0.05, None),
    (INF, 0.035, None),  # 3: stop
    (4.346, 0.222, (1.632, 23.4)),
    (2.07, 0.576, None),  # 5
    (7.057, 0.278, (1.535, 55.7)),
    (-7.992, 0.246, None),
    (-1.314, 0.553, (1.544, 55.9)),
    (-1.394, 0.05, None),
    (-6.271, 0.3, (1.64, 23.3)),  # 10
    (-42.855, 0.05, None),
    (1.384, 0.8, (1.544, 55.9)),
    (1.217, 0.65, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.58, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.83854, -2.7496e-02, 1.8035e-02, -8.0335e-02, 8.4004e-02, -3.8137e-02, -1.0419e-02, 0.0),
    2: (-1.0, -2.6592e-02, 3.4658e-02, 3.4861e-02, -1.7403e-01, 1.2058e-01, -2.5771e-02, 0.0),
    4: (-1.0, -1.4564e-01, 1.6383e-01, 4.2113e-02, -3.3342e-01, 9.7893e-02, 1.4709e-01, 0.0),
    5: (-7.2625, -6.3053e-02, 6.1477e-02, 5.8733e-02, -2.8742e-01, 2.1354e-01, -4.4335e-02, 0.0),
    6: (-1.0, -6.1842e-02, -1.4243e-01, 3.1828e-01, -6.3138e-01, 4.8326e-01, -1.2712e-01, -4.0525e-03),
    7: (1.0, 3.3848e-02, -1.2644e-01, 2.0405e-01, -3.1757e-01, 2.1968e-01, -5.7655e-02, 5.959e-03),
    8: (-7.1825, -5.1222e-02, 1.1548e-01, -4.1068e-02, 5.4138e-03, -1.3292e-03, 3.6294e-04, 0.0),
    9: (-1.3152, -2.6091e-02, 1.1389e-01, -1.5078e-01, 1.3206e-01, -5.7825e-02, 1.1912e-02, -9.2747e-04),
    10: (-6.7946, 1.6377e-02, -2.3407e-02, 7.8411e-03, -1.6847e-03, 2.4198e-04, -3.2088e-05, 0.0),
    11: (1.8346, -5.7419e-03, -1.556e-02, 9.6034e-03, -2.8419e-03, 5.7324e-04, -8.2785e-05, 5.4573e-06),
    12: (-8.0475, -5.278e-02, -1.5023e-02, 1.1862e-02, -2.5296e-03, 2.4069e-04, -9.0567e-06, 3.0349e-08),
    13: (-3.9969, -4.9931e-02, 7.8565e-03, -6.5452e-04, -9.7548e-05, 2.8898e-05, -3.0975e-06, 1.4944e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442274B2/embodiment-4")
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
