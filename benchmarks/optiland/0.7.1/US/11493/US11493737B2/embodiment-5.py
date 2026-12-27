"""US11493737B2/embodiment-5: miniature camera lens, 7 elements, 6.404 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.404 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.542109497, 0.462, (2.001, 29.13)),  # 1
    (-357.0900649, 0.145, None),
    (INF, -0.095, None),  # 3: stop
    (-47.91258137, 0.2, (1.607, 26.6)),
    (5.98006608, 0.662, None),  # 5
    (24.18118235, 1.455, (1.565, 58)),
    (-18.53493788, 0.186, None),
    (22.08973305, 0.442, (1.514, 56.8)),
    (-7.234059452, 0.05, None),
    (-19.51688283, 0.446, (1.661, 20.4)),  # 10
    (22.56127517, 0.684, None),
    (-3.404690424, 2.352, (1.565, 54.5)),
    (-2.50388046, 0.05, None),
    (4.47930309, 1.673, (1.661, 20.4)),
    (2.647093769, 1.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.802, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.798824e-03, -5.632021e-04, -1.188733e-04, 1.596807e-05),
    2: (-50.0, 1.409753e-03, 5.106194e-04, -3.050568e-04, 2.627584e-05),
    4: (29.34883, 1.241225e-02, -3.086597e-04, 1.001208e-04, -1.695453e-05),
    5: (0.1270147, 5.231216e-03, -2.131715e-03, 4.156287e-04, -3.036834e-05),
    6: (-0.9531827, -1.874173e-03, -2.137339e-06, -3.055664e-05, -8.17612e-07),
    7: (-5.484336, -1.748505e-02, 1.044623e-03, -1.908065e-05, -6.238776e-06),
    8: (21.6772, -1.714669e-02, -4.79356e-04, 2.664167e-06, 3.461532e-06),
    9: (-21.81745, -4.008342e-03, -8.33565e-04, 8.489338e-05, -1.04481e-05),
    10: (40.848, -9.23124e-03, -1.477547e-05, 7.042535e-05, -9.966524e-06),
    11: (-16.69264, -7.552707e-03, 1.332538e-04, 1.610644e-05, -7.754682e-07),
    12: (-4.379206, -1.355888e-03, 1.149945e-05, 2.373483e-05, -7.301227e-07),
    13: (-2.686311, -6.8626e-03, 3.513671e-04, -2.422492e-05, 1.301749e-06),
    14: (-0.3403668, -7.813012e-03, 1.567588e-04, -2.685606e-06, -5.830335e-08),
    15: (-4.029276, -2.376038e-03, 6.106226e-05, -1.023616e-06, 3.220507e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493737B2/embodiment-5")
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
