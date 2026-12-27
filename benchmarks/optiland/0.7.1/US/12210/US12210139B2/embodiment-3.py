"""US12210139B2/embodiment-3: wide-angle lens, 10 elements, 6.27 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.27 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.8, (1.806, 40.7)),  # 1
    (6.7897, 1.563, None),
    (INF, 3.055, (1.923, 18.9)),
    (-22.557, -0.11, None),
    (INF, 0.569, None),  # 5: stop
    (-8.195, 0.8, (1.667, 48.4)),
    (12.5106, 0.005, (1.514, 38.8)),
    (12.5106, 3.932, (1.618, 63.4)),
    (-8.0436, 0.1, None),
    (16.4748, 4.205, (1.693, 53.2)),  # 10
    (-10.0105, 0.1, None),
    (24.9928, 3.744, (1.804, 46.6)),
    (-10.4251, 0.005, (1.514, 38.8)),
    (-10.4251, 0.8, (1.847, 23.8)),
    (8.9635, 1.341, None),  # 15
    (INF, 1.333, None),
    (11.229, 4.778, (1.729, 54.7)),
    (31.8085, 1.5, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 0.58, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-98.0, 2.9178e-03, -2.30325e-04, 1.25697e-05, -3.81169e-07, 4.83749e-09),
    2: (-0.352359, 4.40173e-03, -1.48213e-04, 5.25153e-06, 5.43564e-07, 1.42392e-09),
    10: (0.418821, -1.88906e-04, 3.69655e-06, -1.54989e-07, 5.10461e-09, -3.47726e-11),
    11: (-0.601144, 6.1264e-05, 1.1932e-06, 5.64151e-09, -1.09406e-09, 5.09945e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10, 7: 12, 9: 14, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-3")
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
