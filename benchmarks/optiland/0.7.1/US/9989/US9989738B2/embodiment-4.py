"""US9989738B2/embodiment-4: camera lens, 7 elements, 3.684 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.684 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.0869451, 1.712, (1.702, 41.15)),  # 1
    (8.986508926, 6.349, None),
    (-27.97935996, 1.942, (1.564, 60.67)),
    (8.705340157, 1.702, None),
    (21.8770509, 17.922, (1.65, 21.4)),  # 5
    (-26.15707683, 0.601, None),
    (INF, -0.227, None),  # 7: stop
    (9.114678753, 3.92, (1.565, 58)),
    (-7.830556277, 1.136, None),
    (-11.78727651, 1.248, (1.65, 21.4)),  # 10
    (5.114525009, 0.534, None),
    (8.851384767, 3.05, (1.565, 58)),
    (-22.85141918, 0.913, None),
    (21.39584846, 2.517, (1.723, 37.994)),
    (-19.01470236, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 5.394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (5.571672, 5.577569e-06, -2.508372e-08, -7.45015e-10, -8.868128e-11),
    6: (-50.0, -1.443939e-04, 5.02716e-06, -1.618474e-07, 1.968029e-09),
    8: (0.7322888, 4.856375e-05, -3.116934e-06, -2.039761e-08, 2.993186e-09),
    9: (-11.66404, 2.967017e-04, -2.086096e-05, 1.009891e-06, -1.441609e-08),
    10: (-49.17239, -7.009185e-04, -8.000571e-06, 1.225932e-06, -3.390847e-08),
    11: (-4.212033, -1.561099e-04, 1.145895e-05, 1.117148e-06, -4.153877e-08),
    12: (-18.16267, 6.976806e-04, -3.527035e-05, 3.365343e-06, -7.660771e-08),
    13: (11.59021, 3.936844e-04, 1.334116e-05, 2.175558e-07, 4.880462e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989738B2/embodiment-4")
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
