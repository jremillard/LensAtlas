"""US12105355B2/table-14: wide-angle lens, 9 elements, 5.3 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 5.3 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.59, 0.8, (1.91, 35.25)),  # 1
    (9.08, 2.74, None),
    (14.2, 0.7, (1.88, 40.77)),
    (6.82, 5.02, None),
    (-24.04, 8.63, (1.52, 64.05)),  # 5
    (-9.0, 0.1, None),
    (9.3, 2.81, (1.71, 29.67)),
    (12.04, 4.06, None),
    (INF, 0.1, None),  # 9: stop
    (41.27, 1.67, (1.5, 81.61)),  # 10
    (-10.01, 0.5, None),
    (10.19, 2.29, (1.5, 81.61)),
    (-7.92, 0.6, (1.85, 23.78)),
    (32.85, 1.37, None),
    (-12.72, 1.4, (1.81, 40.25)),  # 15
    (-7.19, 1.61, None),
    (-5.69, 0.8, (1.85, 23.78)),
    (-9.03, 2.0, None),
    (INF, 0.3, (1.52, 64.17)),
    (INF, 0.8, None),  # 20
    (INF, 0.5, (1.52, 64.17)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (11.78259, 2.7e-05, -6.49e-07, 2.32e-08),
    6: (0.0, 2.72e-04, -2.43e-06, 2.2e-08),
    7: (0.0, -7.49e-05, 3.05e-06, 4.2e-08),
    8: (0.0, -2.59e-04, 1.52e-05, 1.72e-07),
    15: (0.0, -6.47e-04, -2.17e-05, 3.86e-07),
    16: (0.0, -3.55e-04, -1.67e-05, 4.51e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12105355B2/table-14")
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
