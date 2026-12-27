"""US10191252B2/embodiment-3: miniature camera lens, 7 elements, 5.85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.85 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.358, 1.667, (1.545, 56.1)),  # 1
    (-4.69, -0.139, None),
    (INF, 0.179, None),  # 3: stop
    (-3.075, 0.23, (1.639, 23.3)),
    (-7.654, 0.03, None),  # 5
    (5.317, 0.506, (1.544, 56)),
    (3.105, 0.979, None),
    (81.381, 0.535, (1.66, 20.4)),
    (13.105, 0.239, None),
    (27.545, 0.849, (1.544, 56)),  # 10
    (-3.929, 0.02, (1.485, 53.2)),
    (1.961, 0.558, (1.584, 28.2)),
    (3.474, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.4698, 1.1579e-02, -1.2272e-03, 7.073e-04, -2.304e-04, 1.1097e-05, 0.0, 0.0),
    2: (3.9096, 9.6787e-02, -5.8725e-02, 2.1995e-02, -4.2667e-03, 3.4395e-04, 0.0, 0.0),
    4: (-6.4862, 1.9013e-01, -1.2679e-01, 4.7864e-02, -8.6898e-03, 5.9412e-04, 0.0, 0.0),
    5: (19.182, 2.8936e-01, -1.733e-01, 5.8288e-02, -4.7163e-03, -5.1937e-04, 0.0, 0.0),
    6: (-72.648, 2.043e-01, -1.4086e-01, 5.5719e-02, -9.6962e-03, 5.1909e-04, 0.0, 0.0),
    7: (-25.827, 6.1095e-02, -4.1258e-02, 1.6914e-02, -6.4765e-03, 8.8803e-04, 0.0, 0.0),
    8: (-90.0, -6.4092e-02, 6.8672e-02, -1.3426e-01, 1.2581e-01, -6.5284e-02, 1.2988e-02, 0.0),
    9: (67.977, -9.0895e-02, 6.5432e-02, -8.2094e-02, 6.0292e-02, -2.5196e-02, 4.3151e-03, 0.0),
    10: (-20.253, -7.4824e-02, 2.7228e-02, -5.8938e-02, 5.4251e-02, -2.3865e-02, 3.9876e-03, 0.0),
    11: (-0.59978, 4.5533e-01, -3.6124e-01, 1.5594e-01, -4.1667e-02, 5.9315e-03, -3.2942e-04, 0.0),
    12: (-1.7242, -1.5672e-01, 7.552e-02, -2.1234e-02, -8.3404e-05, 1.6587e-03, -4.1157e-04, 3.3167e-05),
    13: (0.83171, -9.9047e-02, 3.8034e-02, -1.6674e-02, 5.3516e-03, -1.1072e-03, 1.2494e-04, -5.9017e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10191252B2/embodiment-3")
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
