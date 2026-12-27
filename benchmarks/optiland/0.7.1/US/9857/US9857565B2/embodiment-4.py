"""US9857565B2/embodiment-4: camera lens, 7 elements, 3.257 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.28707842, 1.969, (1.517, 64.2)),  # 1
    (10.41156546, 6.619, None),
    (-65.82335914, 1.974, (1.564, 60.67)),
    (7.136976416, 3.231, None),
    (109.5394495, 19.548, (2.001, 29.13)),  # 5
    (-14.7634052, 0.617, None),
    (INF, -0.567, None),  # 7: stop
    (6.668913005, 6.099, (1.497, 81.61)),
    (-7.080243238, 0.054, None),
    (-7.05809847, 0.745, (2.003, 19.32)),  # 10
    (13.8862266, 1.031, None),
    (11.40339084, 3.137, (2.001, 29.13)),
    (-14.24978733, 1.359, None),
    (18.3304549, 2.665, (1.65, 21.4)),
    (14.33265272, 1.2, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (2.346981, -2.241803e-03, -4.842667e-05, -3.019976e-06, 6.197369e-08),
    15: (-2.086054, -3.780031e-04, -9.343606e-05, 1.443111e-06, -6.493857e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857565B2/embodiment-4")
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
