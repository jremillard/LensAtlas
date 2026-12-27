"""US10139602B2/embodiment-6: miniature camera lens, 5 elements, 2.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (251.278844, 1.302, (1.67, 47.23)),  # 1
    (14.11402565, 6.179, None),
    (-33.86571769, 3.356, (1.497, 81.61)),
    (9.241205415, 13.26, None),
    (-2641.119677, 10.505, (1.583, 46.42)),  # 5
    (-9.093943033, 4.686, None),
    (INF, -0.416, None),  # 7: stop
    (6.049021861, 4.776, (1.497, 81.61)),
    (-3.60534441, 0.05, None),
    (-14.87560582, 3.579, (2.003, 19.32)),  # 10
    (9.234852756, 1.0, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 1.236, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-25.62329, 9.454571e-06, -2.277328e-09, -4.803051e-12, 2.680735e-14),
    2: (-0.02912499, -1.947716e-04, 3.58133e-07, -5.528581e-10, 1.004727e-13),
    3: (0.009104763, 4.091135e-05, 7.997316e-08, -1.72452e-10, -2.377498e-12),
    4: (-0.06551761, 2.656742e-04, -1.549762e-07, -2.460257e-08, -3.635759e-10),
    5: (50.0, -1.123925e-04, 2.032107e-06, 6.961213e-08, -8.914927e-10),
    6: (0.4490326, 1.012906e-03, -1.138757e-05, 5.303658e-07, -4.837663e-09),
    8: (-0.03323211, 1.727857e-03, -9.12343e-05, 1.55186e-05, -2.644098e-06),
    9: (-0.05999736, 6.082862e-03, -7.325175e-04, 7.183998e-05, -2.535877e-06),
    10: (10.25271, -3.299718e-03, -5.339838e-04, 1.343448e-05, -1.928414e-06),
    11: (-33.57327, 1.472096e-03, -4.207138e-04, 3.45119e-05, -8.780471e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139602B2/embodiment-6")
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
