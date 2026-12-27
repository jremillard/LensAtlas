"""US9857561B2/table-24: miniature camera lens, 7 elements, 3.619 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.619 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.10426334, 1.607, (1.565, 58)),  # 1
    (9.255439762, 5.5, None),
    (-58.90400138, 1.749, (1.565, 58)),
    (6.662706341, 2.647, None),
    (29.09109008, 17.857, (1.607, 26.6)),  # 5
    (-11.37988757, -0.446, None),
    (INF, 0.598, None),  # 7: stop
    (8.040056837, 2.876, (1.565, 58)),
    (-10.27065751, 0.215, None),
    (-12.45509357, 2.717, (1.65, 21.4)),  # 10
    (7.053163688, 0.902, None),
    (58.81455499, 0.71, (1.565, 58)),
    (-16.31846404, 0.054, None),
    (9.010440399, 1.133, (1.565, 58)),
    (40.8618782, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 5.581, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.5431638, 8.379291e-07, 2.17549e-09, 6.03095e-12, 6.535552e-15, 2.253664e-16, 8.31751e-19),
    2: (-0.006143812, -8.101187e-05, -2.692783e-07, -3.925559e-09, -2.953162e-11, -1.569437e-13, -4.46516e-15),
    3: (-0.1126791, -5.097531e-07, -1.06498e-08, 1.683752e-10, -5.733586e-12, -1.027334e-13, 1.518858e-15),
    4: (-0.02671854, 5.598539e-05, -3.507016e-07, -4.088346e-08, -3.081001e-09, -3.776356e-11, 2.893789e-24),
    5: (-16.80448, -4.846358e-05, -6.365051e-07, -2.443998e-08, -9.614855e-10, 1.90122e-12, -9.9982e-24),
    6: (-2.161066, 1.513667e-04, 5.954776e-06, -9.381846e-08, 1.749383e-08, 5.404696e-22, 9.847705e-26),
    8: (-0.2081111, -3.688016e-05, 2.916795e-06, 9.972122e-08, 2.008125e-09, -3.853368e-21, -3.348451e-25),
    9: (0.498179, -4.774975e-05, 2.829436e-06, -1.337468e-08, 4.417911e-10, 2.835261e-21, 3.223049e-25),
    10: (-0.0570009, 4.375074e-05, -4.049646e-06, -1.252542e-07, -7.401796e-09, -2.127705e-21, -1.274401e-25),
    11: (-1.512649, -3.025861e-04, -6.654301e-07, 1.209948e-07, -3.445727e-08, -8.882087e-21, -7.359028e-25),
    12: (23.69796, -1.294194e-05, -2.327251e-06, -1.058473e-07, -1.608076e-08, -8.644212e-22, -7.363413e-26),
    13: (-9.328626, 1.860419e-04, 1.144988e-05, 3.886915e-07, 1.241203e-08, 1.037124e-21, 1.027347e-25),
    14: (-0.2625307, -6.075306e-05, -1.111664e-06, 8.633175e-08, 1.900793e-09, -5.558032e-10, -2.071753e-25),
    15: (48.31787, 9.497582e-05, 1.734454e-06, 8.589727e-08, 1.948095e-09, 6.962163e-22, 8.177633e-26),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-24")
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
