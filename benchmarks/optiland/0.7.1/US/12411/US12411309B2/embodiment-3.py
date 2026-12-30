"""Camera lens, 6 elements, 15.004 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 9.3775

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (8.2978, -0.00021422, -2.7935e-07, 2.1609e-08, -5.8891e-10, 1.4327e-11, -1.4697e-13, 5.8811e-16, -1.9919e-18, 0.0),
    3: (3.5679, -0.00022265, 1.0342e-06, 4.0963e-09, 8.8149e-10, -4.9414e-11, 1.4867e-12, -2.0991e-14, 9.792e-17, 1.7569e-19),
    13: (6.0394, -0.002146, 3.8383e-05, -2.1124e-05, 6.2143e-06, -1.3309e-06, 1.8574e-07, -1.5374e-08, 6.8542e-10, -1.28e-11),
    14: (42.268, -0.0014614, -6.0096e-05, 3.2606e-05, -7.0854e-06, 9.3256e-07, -7.4808e-08, 3.5748e-09, -9.2939e-11, 1.0034e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -10.611, None),  # 1
    (41.985, 4.0, 1.8017),
    (28.089, 6.611, None),
    (INF, -0.99, None),  # 4: stop
    (12.817, 2.282, 1.6204),  # 5
    (-32.853, 0.05, None),
    (9.888, 1.811, 1.6204),
    (200.0, 0.002, None),
    (200.0, 3.103, 1.7552),
    (5.776, 0.251, None),  # 10
    (6.55, 2.684, 1.7995),
    (9.891, 1.767, None),
    (-16.098, 4.0, 1.5806),
    (-480.0, 0.2, None),
    (INF, 0.4, 1.5233),  # 15
    (INF, 1.0, None),
    (INF, 0.4, 1.5168),
    (INF, 0.129, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12411309B2/embodiment-3")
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
lens = build(ROWS, angle=16.94)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
