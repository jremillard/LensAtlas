"""US10162157B2/embodiment-6: camera lens, 7 elements, 12.735 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 12.735 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.973, None),  # 1: stop
    (4.968101946, 2.593, (1.565, 58)),
    (27.48705714, 0.05, None),
    (6.439955554, 0.445, (1.661, 20.4)),
    (4.13894355, 1.079, None),  # 5
    (7.183399436, 0.398, (1.583, 30.2)),
    (7.047502098, 0.464, None),
    (13.14158239, 1.266, (1.565, 58)),
    (81.06220952, 1.633, None),
    (-24.0646246, 1.087, (1.64, 23.3)),  # 10
    (-7.333592711, 0.358, None),
    (-33.3370455, 0.92, (1.583, 30.2)),
    (7.524036279, 0.216, None),
    (8.928204847, 1.132, (1.607, 26.6)),
    (7.200664007, 1.0, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.458, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.05219626, -5.467945e-05, -3.237865e-06, 1.297648e-07, -3.974113e-08),
    3: (-6.842887, -2.459583e-04, -1.18594e-05, 2.668918e-06, -6.035427e-08),
    4: (-0.2817088, -6.026961e-03, 2.803447e-04, 3.474776e-06, -3.675583e-07),
    5: (0.2300609, -7.148339e-03, 3.184261e-04, -2.921596e-06, 7.04057e-08),
    6: (-0.2026055, -4.980403e-03, 1.916247e-04, -2.457163e-05, 1.312472e-06),
    7: (-3.345805, -5.94589e-03, 1.559549e-04, -1.05526e-05, 1.071031e-06),
    8: (-17.21279, -2.265891e-03, -2.701198e-04, 3.590447e-05, -8.469606e-07),
    9: (26.28676, -2.063995e-03, -2.368797e-04, 1.886941e-05, -7.180368e-07),
    10: (39.7173, 1.068655e-04, -2.491712e-04, -1.110971e-05, -6.4257e-09),
    11: (1.751278, 1.132525e-03, -2.827112e-05, -2.175342e-05, 1.138806e-06),
    12: (50.0, -6.415275e-03, -2.37776e-05, 1.048913e-05, -3.345874e-07),
    13: (-11.97987, -2.584385e-03, -3.748319e-06, 1.849831e-06, -5.518224e-08),
    14: (-50.0, -2.953212e-03, 6.321523e-05, 1.517537e-06, -6.632441e-08),
    15: (-25.43751, -4.044823e-03, 1.028798e-04, -2.936629e-08, -2.845261e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162157B2/embodiment-6")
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
