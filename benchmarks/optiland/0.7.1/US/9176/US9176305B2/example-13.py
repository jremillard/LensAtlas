"""US9176305B2/example-13: camera lens, 6 elements, 4.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.4134, 1.75, (1.58913, 61.1)),  # 1
    (3.4432, 1.5, None),
    (16.4484, 2.5, (1.883, 40.8)),
    (-16.0627, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-14.0655, 0.8, (1.61396, 25.5)),
    (6.3672, 0.5, None),
    (23.6949, 2.9, (1.58313, 59.4)),
    (-3.877, 0.15, None),
    (4.8894, 3.0, (1.53389, 56)),  # 10
    (-7.5454, 1.0, None),
    (-4.8965, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.0753, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.9612952e-02, -8.8421271e-02, 9.3011686e-02, -5.8532856e-02, 1.9853799e-02, -2.9121871e-03),
    7: (-1.0, 6.4538103e-03, -1.9162594e-02, 6.3765768e-03, 2.5934278e-03, -1.8880706e-03, 3.0815955e-04),
    10: (-1.0, -1.2166319e-03, 2.3057442e-03, -1.355771e-03, 6.9500661e-04, -1.6462068e-04, 2.0356461e-05),
    11: (-1.0, 7.8113687e-03, -8.4375912e-03, 4.9521367e-03, -1.7197136e-03, 3.4340257e-04, -2.657506e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-13")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
