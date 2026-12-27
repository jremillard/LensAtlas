"""US8514500B2/embodiment-2: miniature camera lens, 5 elements, 4.27 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.27 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.156, None),  # 1: stop
    (1.54098, 0.616, (1.544, 55.9)),
    (17.4321, 0.17, None),
    (-23.3754, 0.24, (1.65, 21.4)),
    (6.4411, 0.751, None),  # 5
    (-0.96021, 0.434, (1.544, 55.9)),
    (-0.85608, 0.05, None),
    (3.0848, 0.689, (1.544, 55.9)),
    (1.26838, 0.289, None),
    (15.5683, 0.511, (1.544, 55.9)),  # 10
    (-13.4387, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.557, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.8518, 1.27547e-02, -1.32905e-02, 6.02863e-03, -1.6244e-01, 2.46442e-01, -2.08496e-01, 1.82208e-02),
    3: (-1.0, -1.02863e-01, -4.88372e-02, -5.04314e-03, -3.49738e-02, -3.80431e-03, 6.30067e-02, -5.23746e-02),
    4: (-1.0, -4.15944e-02, 8.29281e-02, -4.17623e-02, -9.57157e-02, 2.24983e-01, -9.07229e-02, -4.37573e-04),
    5: (-88.5059, 1.11272e-01, 4.58523e-02, 1.13394e-01, -1.15633e-01, -1.02447e-01, 2.98226e-01, -1.27673e-01),
    6: (-4.18476, -3.98601e-01, 1.87222e-01, 1.64963e-01, 1.01572e-02, -5.17703e-01, 6.74499e-01, -3.2345e-01),
    7: (-1.34473, -2.8827e-02, -3.98363e-02, 4.74752e-02, 7.367e-02, -2.34679e-02, -3.93583e-02, 1.67062e-02),
    8: (-48.2527, -6.14676e-02, 3.47282e-02, -1.16426e-02, 1.02889e-03, 2.02177e-04, -2.98685e-05, 0.0),
    9: (-7.45465, -5.85691e-02, 1.98032e-02, -6.10426e-03, 7.70721e-04, -8.45191e-06, -6.04899e-06, 0.0),
    10: (-16.1975, -1.12813e-02, -4.35803e-04, 5.26464e-04, 6.73205e-06, -1.16679e-05, 0.0, 0.0),
    11: (-70.0, -1.85327e-02, 5.28739e-03, -1.69459e-04, -3.79865e-05, -2.13405e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-2")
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
