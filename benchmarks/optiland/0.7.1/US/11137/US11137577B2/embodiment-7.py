"""US11137577B2/embodiment-7: miniature camera lens, 6 elements, 5.32 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.32 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.522, None),  # 1: stop
    (1.499, 0.801, (1.545, 56.1)),
    (-22.879, 0.172, None),
    (-8.6, 0.15, (1.639, 23.3)),
    (2.939, 0.334, None),  # 5
    (INF, 0.177, None),
    (9.089, 0.289, (1.669, 19.4)),
    (-200.0, 1.03, None),
    (3.375, 0.443, (1.544, 56)),
    (2.084, 0.378, None),  # 10
    (200.0, 0.466, (1.566, 37.4)),
    (-200.0, 0.207, None),
    (-2.316, 0.349, (1.639, 23.2)),
    (-3.871, 0.15, None),
    (INF, 0.145, (1.517, 64.2)),  # 15
    (INF, 0.083, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.27447, 9.7071e-03, 9.8405e-03, -6.333e-03, 6.849e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, 2.3701e-02, 2.81e-02, -4.7414e-02, 4.3263e-02, -1.7934e-02, 0.0, 0.0, 0.0),
    4: (-73.424, 2.4849e-02, 1.2703e-01, -2.0296e-01, 1.4531e-01, -5.2026e-02, 0.0, 0.0, 0.0),
    5: (-26.312, 1.3954e-01, 9.7669e-02, -2.6621e-01, 4.9442e-01, -4.4476e-01, 1.7242e-01, 0.0, 0.0),
    7: (55.828, -1.2486e-01, 9.6491e-02, -3.5031e-02, 9.0581e-02, -4.9338e-02, 0.0, 0.0, 0.0),
    8: (45.846, -9.2174e-02, 4.0627e-02, 1.2473e-01, -1.9159e-01, 1.8656e-01, -6.612e-02, 0.0, 0.0),
    9: (-2.242, -1.9733e-01, 8.088e-02, -1.1805e-01, 7.7647e-02, -2.0456e-02, 1.9503e-03, 0.0, 0.0),
    10: (-16.669, -2.8584e-02, -5.2936e-02, 3.625e-02, -1.9045e-02, 7.2934e-03, -1.4587e-03, 1.1034e-04, 0.0),
    11: (-69.742, -1.3825e-01, 1.183e-01, -4.9561e-02, 1.0482e-02, -9.1376e-04, -7.9979e-06, 4.0467e-06, 0.0),
    12: (-99.0, 9.6152e-02, -1.6214e-01, 9.5745e-02, -2.4925e-02, 1.8203e-03, 4.0971e-04, -8.6846e-05, 4.6821e-06),
    13: (-17.577, 2.2334e-01, -2.5295e-01, 1.3519e-01, -3.9198e-02, 6.3833e-03, -5.5062e-04, 1.9581e-05, 0.0),
    14: (-23.017, 4.1556e-02, -7.2118e-02, 4.2708e-02, -1.218e-02, 1.8866e-03, -1.5411e-04, 5.2136e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-7")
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
