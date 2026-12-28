"""US12411309B2/embodiment-2: camera lens, 6 elements, 15.128 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.128 / 1.6
HALF_FIELD = 16.905

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -9.076, None),  # 1: stop
    (17.051, 2.465, (1.8017, 40.63)),
    (10.937, 6.744, None),
    (-200.0, 2.465, (1.6204, 60.37)),
    (-11.417, 0.029, None),  # 5
    (11.552, 4.0, (1.6204, 60.37)),
    (-45.674, 0.002, None),
    (-45.674, 0.841, (1.7552, 27.55)),
    (10.296, 0.579, None),
    (15.083, 1.99, (1.7995, 42.25)),  # 10
    (800.0, 7.42, None),
    (-7.5, 0.992, (1.5806, 60.08)),
    (-15.2, 0.6, None),
    (INF, 0.5, (1.5233, 54.52)),
    (INF, 0.8, None),  # 15
    (INF, 0.5, (1.5168, 64.17)),
    (INF, 0.104, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.0893, -2.3688e-04, -4.2406e-06, 4.6263e-08, -3.5705e-09, 1.8138e-10, -4.9541e-12, 6.2628e-14, -2.5233e-16, 0.0),
    3: (2.2397, -5.323e-04, -5.0214e-06, -7.715e-07, 1.1344e-07, -1.0571e-08, 5.955e-10, -2.0308e-11, 3.8241e-13, -3.0984e-15),
    12: (-8.7189, 3.1136e-03, -2.9717e-04, 3.5119e-05, -3.3458e-06, 2.1717e-07, -9.2722e-09, 2.5189e-10, -3.9478e-12, 2.6939e-14),
    13: (-199.0, 6.7294e-04, 7.4657e-04, -1.7164e-04, 2.4976e-05, -2.4096e-06, 1.5259e-07, -6.0625e-09, 1.3642e-10, -1.3144e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411309B2/embodiment-2")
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
