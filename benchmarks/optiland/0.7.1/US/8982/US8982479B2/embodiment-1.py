"""US8982479B2/embodiment-1: wide-angle lens, 4 elements, 1.42 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.42 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.215, 1.0, (1.729, 54.5)),  # 1
    (2.5, 2.19, None),
    (-4.58, 1.159, (1.64, 23.3)),
    (-2.533, 0.664, None),
    (INF, 0.421, None),  # 5: stop
    (10.165, 1.265, (1.544, 55.9)),
    (-0.661, 0.17, None),
    (-0.409, 0.35, (1.64, 23.3)),
    (-0.708, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.3, None),
    (INF, 0.8, (1.517, 64.2)),
    (INF, 1.005, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.5691, 1.7495e-02, -4.0283e-03, 4.8859e-04, 1.7863e-05),
    4: (-8.809, -1.798e-02, 1.2812e-03, 2.0468e-04, -7.2716e-05),
    6: (-1.0, -3.438e-02, -5.8189e-02, 8.7163e-02, -1.6733e-01),
    7: (-1.4171, 2.3023e-01, -7.4793e-01, 6.4012e-01, -2.2439e-01),
    8: (-1.901, -2.4873e-01, 1.27e-01, -2.7495e-02, 4.0972e-02),
    9: (-2.9655, -2.0204e-01, 2.3778e-01, -1.1258e-01, 2.7122e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982479B2/embodiment-1")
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
