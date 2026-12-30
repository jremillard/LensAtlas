"""Camera lens, 4 elements, 11.344 mm, f/5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 2.1942

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.53067, -0.0015941, 8.5255e-06, -1.3595e-05, 7.5269e-07, -1.7538e-08, 1.1111e-10),
    3: (-0.61143, -0.0027294, 5.0415e-05, -7.0192e-05, 6.1402e-06, -2.5268e-07, 2.212e-09),
    5: (-1.7096, -0.00017174, 9.6406e-06, 7.1006e-09, 5.4168e-07, -9.3055e-08, 5.7578e-09),
    6: (-3.1265, -0.00040643, 3.9021e-05, -8.1945e-06, 1.9513e-06, -2.08e-07, 9.1076e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -9.554, None),  # 1
    (3.8, 1.534, 1.4969),
    (2.553, 8.02, None),
    (INF, 3.054, None),  # 4: stop
    (11.293, 1.824, 1.6192),  # 5
    (-7.641, 0.862, None),
    (-22.804, 1.893, 1.804),
    (-6.117, 0.0, None),
    (-6.117, 2.998, 1.6989),
    (24.974, 8.834, None),  # 10
    (INF, 0.9, 1.5168),
    (INF, 0.081, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12585086B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
lens = build(ROWS, angle=28.085)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
