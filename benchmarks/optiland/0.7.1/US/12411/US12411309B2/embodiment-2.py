"""Camera lens, 6 elements, 15.128 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 9.455

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.0893, -0.00023688, -4.2406e-06, 4.6263e-08, -3.5705e-09, 1.8138e-10, -4.9541e-12, 6.2628e-14, -2.5233e-16, 0.0),
    3: (2.2397, -0.0005323, -5.0214e-06, -7.715e-07, 1.1344e-07, -1.0571e-08, 5.955e-10, -2.0308e-11, 3.8241e-13, -3.0984e-15),
    13: (-8.7189, 0.0031136, -0.00029717, 3.5119e-05, -3.3458e-06, 2.1717e-07, -9.2722e-09, 2.5189e-10, -3.9478e-12, 2.6939e-14),
    14: (-199.0, 0.00067294, 0.00074657, -0.00017164, 2.4976e-05, -2.4096e-06, 1.5259e-07, -6.0625e-09, 1.3642e-10, -1.3144e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -9.076, None),  # 1
    (17.051, 2.465, 1.8017),
    (10.937, 6.611, None),
    (INF, 0.133, None),  # 4: stop
    (-200.0, 2.465, 1.6204),  # 5
    (-11.417, 0.029, None),
    (11.552, 4.0, 1.6204),
    (-45.674, 0.002, None),
    (-45.674, 0.841, 1.7552),
    (10.296, 0.579, None),  # 10
    (15.083, 1.99, 1.7995),
    (800.0, 7.42, None),
    (-7.5, 0.992, 1.5806),
    (-15.2, 0.6, None),
    (INF, 0.5, 1.5233),  # 15
    (INF, 0.8, None),
    (INF, 0.5, 1.5168),
    (INF, 0.104, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12411309B2/embodiment-2")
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
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=16.905)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
