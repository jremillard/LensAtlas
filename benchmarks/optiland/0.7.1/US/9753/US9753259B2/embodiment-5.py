"""US9753259B2/embodiment-5: camera lens, 6 elements, 2.731 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.731 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (158.7125, 1.948162, (1.497, 81.61)),  # 1
    (7.8886, 2.278267, None),
    (11.97618, 2.45277, (1.565, 58)),
    (3.27125, 7.678807, None),
    (6.83055, 1.143514, (1.85026, 32.2)),  # 5
    (52.83123, 2.168908, None),
    (INF, 0.613869, None),  # 7: stop
    (40.58743, 2.815528, (1.565, 58)),
    (-4.03654, 0.05, None),
    (-3.52936, 0.42814, (2.00272, 19.32)),  # 10
    (-7.34922, 1.081539, None),
    (4.14836, 4.775589, (1.565, 58)),
    (17.29949, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.713831, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.927525, 2.13966e-04, -2.05886e-06, -5.15866e-08, -1.06716e-09),
    4: (-0.604339, 4.54505e-05, 1.85939e-05, -9.01497e-07, -1.67996e-07),
    8: (-32.086794, -2.71924e-03, -3.3557e-04, 1.48631e-04, -4.21909e-05),
    9: (0.900289, -1.018e-02, 1.40865e-03, -1.21578e-04, 6.56126e-06),
    12: (-5.698577, 1.13955e-03, -2.5217e-05, 1.81875e-06, -3.27995e-08),
    13: (7.307759, 8.80338e-04, -4.77208e-05, -2.00898e-06, 7.62651e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753259B2/embodiment-5")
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
