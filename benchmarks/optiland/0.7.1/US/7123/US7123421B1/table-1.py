"""US7123421B1/table-1: zoom lens, 20 elements, 87 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 87 / 2.7

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-1.0493, 4.1484e-07, 1.0025e-11, 2.9558e-14, -7.0724e-18),
    25: (0.0, 9.4858e-06, 6.2385e-09, 5.7827e-12, 1.0431e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1063.066, 3.0, (1.8159999999999998, 46.6)),  # 1
    (51.696, 20.347, None),
    (-211.395, 2.8, (1.439, 95)),
    (2053.522, 0.15, None),
    (110.458, 8.881, (1.8050000000000002, 25.4)),  # 5
    (658.34, 1.75, None),
    (123.797, 10.542, (1.603, 65.5)),
    (-169.812, 0.125, None),
    (116.511, 2.35, (1.847, 23.8)),
    (45.106, 10.911, (1.4969999999999999, 81.6)),  # 10
    (873.71, 0.125, None),
    (66.583, 6.872, (1.8159999999999998, 46.6)),
    (973.939, 29.24, None),
    (151.327, 1.45, (1.717, 47.9)),
    (28.614, 6.213, None),  # 15
    (-115.404, 1.45, (1.639, 55.4)),
    (33.001, 4.664, (1.847, 23.8)),
    (-11785.6, 2.861, None),
    (-40.025, 1.45, (1.6139999999999999, 55)),
    (140.781, 1.0, None),  # 20
    (49.273, 2.549, (1.883, 40.8)),
    (110.396, 1.637, None),
    (INF, 0.518, None),  # 23: stop
    (43.816, 3.253, (1.4969999999999999, 81.6)),
    (873.71, 4.116, None),  # 25
    (-35.604, 1.45, (1.517, 52.4)),
    (100.434, 1.681, None),
    (82.308, 7.242, (1.4969999999999999, 81.6)),
    (-35.982, 0.1, None),
    (41.224, 7.435, (1.439, 95)),  # 30
    (-63.519, 0.1, None),
    (82.45, 3.224, (1.808, 22.8)),
    (-190.474, 1.45, (2.0033, 28.27328)),
    (26.399, 7.305, None),
    (201.165, 1.886, (1.808, 22.8)),  # 35
    (-910.736, 0.1, None),
    (35.778, 5.071, (1.439, 95)),
    (-576.303, 67.689, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7123421B1/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
