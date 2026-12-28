"""US12800883B2/table-1: wide-angle lens, 7 elements, 4.305 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.305 / 2.04
HALF_FIELD = 69.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.408, None),  # 1: stop
    (40.0, 0.7, (1.5891, 61.25)),
    (2.718, 1.971, None),
    (-8.012, 1.003, (1.81, 41)),
    (-55.631, 0.634, None),  # 5
    (10.737, 1.517, (1.7725, 49.61)),
    (-8.392, 0.48, None),
    (28.93, 1.45, (1.5891, 61.25)),
    (-9.045, 0.08, None),
    (6.796, 2.806, (1.5928, 68.35)),  # 10
    (-3.639, 0.0, None),
    (-3.639, 0.5, (1.7847, 25.72)),
    (29.397, 1.486, None),
    (-181.63, 2.373, (1.5891, 61.16)),
    (-18.596, 0.055, None),  # 15
    (INF, 0.7, (1.5168, 64.21)),
    (INF, 2.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    4: (-1.1731, -1.0015e-02, -9.1127e-04, 1.4537e-03, -1.1263e-03, 5.3196e-04, -1.5055e-04, 2.378e-05, -1.7757e-06, 3.7314e-08, 0.0),
    5: (0.78331, -6.1139e-03, -8.3667e-04, 1.8657e-03, -1.4834e-03, 7.1218e-04, -2.0774e-04, 3.5556e-05, -3.2405e-06, 1.1954e-07, 0.0),
    14: (295.72, -8.5815e-03, 4.2307e-04, -4.2805e-04, 1.5973e-04, -3.5852e-05, 4.7089e-06, -3.4922e-07, 1.3588e-08, -2.0815e-10, 0.0),
    15: (7.5303, -5.1172e-03, 2.2229e-04, -1.7534e-04, 7.3433e-05, -1.7955e-05, 2.7517e-06, -2.6737e-07, 1.5989e-08, -5.3614e-10, 7.7115e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800883B2/table-1")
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
