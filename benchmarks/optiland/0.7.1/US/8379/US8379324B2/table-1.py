"""US8379324B2/table-1: miniature camera lens, 5 elements, 4.14 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.14 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.73603, 0.631, (1.544, 55.9)),  # 1
    (-18.5096, 0.038, None),
    (INF, 0.008, None),  # 3: stop
    (4.0766, 0.264, (1.634, 23.8)),
    (1.85267, 0.602, None),  # 5
    (-3.812, 0.287, (1.634, 23.8)),
    (-47.3934, 0.252, None),
    (12.9874, 1.065, (1.544, 55.9)),
    (-1.06534, 0.51, None),
    (-1.06382, 0.345, (1.544, 55.9)),  # 10
    (-18.4502, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.726016, 1.73325e-02, 2.43582e-02, -4.91007e-02, 5.50506e-02, -3.34017e-02, 5.21552e-03, 0.0),
    2: (-1.0, 8.42251e-03, 5.18034e-02, -5.35781e-02, -6.57263e-02, 1.19766e-01, -4.98156e-02, 0.0),
    4: (-7.50656, -7.85854e-02, 1.85765e-01, -1.89019e-01, 1.2856e-01, -1.05664e-01, 8.44373e-02, 0.0),
    5: (-1.0, -1.02422e-01, 1.41611e-01, -8.06089e-02, 1.82684e-02, 3.10189e-02, -5.02247e-04, 0.0),
    6: (3.0, -2.69651e-01, 8.93336e-02, -1.75391e-01, 1.87723e-01, -2.52004e-02, 2.49936e-04, 0.0),
    7: (-1.0, -2.73081e-01, 1.70993e-01, -1.28326e-01, 8.02572e-02, -3.12027e-03, -5.82394e-03, 0.0),
    8: (-1.0, -1.39149e-01, 7.38942e-02, 9.50584e-03, -1.9339e-02, 6.44817e-03, -7.68452e-04, 0.0),
    9: (-0.747279, 9.05801e-02, -3.22101e-02, 3.62534e-02, -1.085e-02, 1.2083e-03, -3.4309e-05, 0.0),
    10: (-2.13568, 1.15389e-01, -4.26279e-02, 7.52812e-03, -6.83537e-04, 5.17745e-05, -3.81357e-06, 6.92412e-08),
    11: (-1.0, 3.03435e-02, -1.60039e-02, 1.96761e-03, 1.70253e-05, -2.00616e-05, -1.72308e-06, 4.07827e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-1")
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
