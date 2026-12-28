"""US12800883B2/table-5: wide-angle lens, 7 elements, 4.342 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.342 / 2.04
HALF_FIELD = 68.365

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.642, None),  # 1: stop
    (31.713, 0.905, (1.5891, 61.25)),
    (2.979, 1.708, None),
    (-8.044, 1.058, (1.81, 41)),
    (-72.88, 1.037, None),  # 5
    (10.465, 1.132, (1.7725, 49.61)),
    (-9.011, 0.976, None),
    (25.627, 0.675, (1.5891, 61.25)),
    (-9.851, 0.162, None),
    (6.944, 2.723, (1.5639, 60.79)),  # 10
    (-3.733, 0.0, None),
    (-3.733, 0.514, (1.7847, 25.72)),
    (28.8, 1.457, None),
    (-63.939, 2.351, (1.5891, 61.16)),
    (-8.719, 0.124, None),  # 15
    (INF, 0.7, (1.5168, 64.21)),
    (INF, 2.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-2.5474, -7.8801e-03, -5.0649e-03, 7.8441e-03, -6.8856e-03, 3.4036e-03, -9.0337e-04, 1.11e-04, -2.3393e-06, -4.3346e-07),
    5: (-69.924, -6.0269e-03, 5.1905e-03, -1.3157e-02, 1.5778e-02, -1.0188e-02, 3.8194e-03, -8.3388e-04, 9.8514e-05, -4.8742e-06),
    14: (-6770.2, -1.035e-02, 3.8277e-03, -2.3766e-03, 8.7103e-04, -2.0063e-04, 2.9093e-05, -2.5753e-06, 1.2723e-07, -2.6902e-09),
    15: (-5.7982, 1.8607e-04, -1.663e-03, 4.4608e-04, -6.9673e-05, 5.9909e-06, -2.0766e-07, -6.1416e-09, 7.2531e-10, -1.6717e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800883B2/table-5")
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
