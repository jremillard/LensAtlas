"""US12242135B2/table-5: camera lens, 6 elements, 10.137 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 10.137 / 2
HALF_FIELD = 30.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.934, 2.778, (1.777, 49.6)),  # 1
    (6.96, 3.74, None),
    (26.48, 1.0, (1.884, 41)),
    (5.252, 5.325, None),
    (INF, 1.111, None),  # 5: stop
    (7.877, 2.067, (1.779, 36.2)),
    (-13.424, 1.226, None),
    (-13.414, 0.515, (1.82, 26.3)),
    (4.445, 2.658, (1.782, 44.7)),
    (-25.639, 1.675, None),  # 10
    (-13.412, 1.306, (1.595, 68.6)),
    (-7.265, 2.722, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.55, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 4.526, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.00556e-04, 2.75929e-06, 0.0, 0.0),
    4: (0.0, 2.00965e-04, -1.34756e-07, 0.0, 0.0),
    6: (0.0, 2.80697e-05, 2.12179e-06, 0.0, 0.0),
    7: (0.0, 3.86819e-04, -4.9022e-07, 0.0, 0.0),
    11: (9.6263, 4.40961e-04, 1.30091e-06, 7.61748e-10, -8.97563e-08),
    12: (1.1922, 1.41768e-03, 2.73979e-05, -4.20402e-07, -1.56414e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12242135B2/table-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
