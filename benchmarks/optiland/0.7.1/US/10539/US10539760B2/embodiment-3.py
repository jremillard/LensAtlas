"""US10539760B2/embodiment-3: wide-angle lens, 6 elements, 4.21 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.21 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.678, 1.2, (1.804, 46.5)),  # 1
    (4.279, 4.474, None),
    (-4.896, 2.561, (1.657, 21.2)),
    (-7.028, 0.1, None),
    (10.568, 3.0, (1.804, 46.5)),  # 5
    (-27.22, 1.829, None),
    (INF, 1.078, None),  # 7: stop
    (7.377, 2.35, (1.534, 55.9)),
    (-7.282, -0.439, None),
    (INF, 0.539, None),  # 10
    (-111.885, 1.052, (1.657, 21.2)),
    (5.058, 0.192, None),
    (23.111, 1.782, (1.534, 55.9)),
    (-10.814, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.087, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.019837, 1.3641e-03, 3.6003e-05, 8.8546e-07, 0.0),
    4: (-4.5223, -7.6415e-04, 4.7067e-05, -7.8002e-07, 0.0),
    8: (2.7464, 8.8365e-04, 3.51e-06, -6.3775e-06, 0.0),
    9: (-2.5493, -3.2397e-03, 1.7601e-03, -2.5194e-04, 1.1356e-05),
    11: (99.0, -1.7139e-02, 3.0129e-03, -3.1224e-04, 1.2876e-05),
    12: (-4.6769, -5.8868e-04, 1.3431e-04, -1.8861e-06, 1.9005e-07),
    13: (33.221, 1.4592e-02, -1.8755e-03, 1.4204e-04, -4.5094e-06),
    14: (8.0118, 4.8868e-03, 1.0212e-04, 8.3212e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10539760B2/embodiment-3")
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
