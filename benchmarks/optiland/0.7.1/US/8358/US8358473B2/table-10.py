"""US8358473B2/table-10: miniature camera lens, 4 elements, 3.33 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.33 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.45136, 0.438, (1.544, 55.9)),  # 1
    (-38.61, 0.004, None),
    (INF, 0.077, None),  # 3: stop
    (2.64689, 0.23, (1.65, 21.4)),
    (1.32146, 0.527, None),  # 5
    (-2.14713, 0.488, (1.544, 55.9)),
    (-1.86978, 0.541, None),
    (1.15247, 0.59, (1.535, 56.3)),
    (1.01295, 0.6, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.367979, 6.94373e-03, -4.72389e-02, 1.14364e-01, -2.80084e-01, 0.0, 0.0),
    2: (-70.3192, -7.62775e-02, 2.39718e-01, -7.12219e-01, 5.21979e-01, 0.0, 0.0),
    4: (-35.998, 6.0308e-02, -1.64776e-02, -1.4161e-02, -1.61531e-01, 0.0, 0.0),
    5: (1.90425, -2.44677e-01, 3.17974e-01, -9.42666e-01, 1.40655e+00, -1.96482e+00, 0.0),
    6: (-1.63603, -3.11333e-01, 1.9551e-01, -4.61335e-01, 1.34454e-01, 7.96772e-01, 0.0),
    7: (-0.00051997, -4.59108e-01, 6.05835e-01, -7.60033e-01, 4.03991e-01, 0.0, 0.0),
    8: (-4.71886, -2.45437e-01, 1.1192e-01, -2.13107e-02, 1.41859e-04, 6.38335e-04, -7.21936e-05),
    9: (-3.93956, -1.52632e-01, 6.81965e-02, -2.57787e-02, 6.48915e-03, -1.01321e-03, 7.8463e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-10")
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
