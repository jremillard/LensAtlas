"""Miniature camera lens, 3 elements, 1.897 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.774286

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (8.4921, -0.7041, 18.404, -332.56, 3278.6, -19308.0, 69539.0, -150280.0, 179100.0, -90599.0),
    3: (93.341, -0.66947, 28.361, -601.66, 8106.9, -70804.0, 410040.0, -1506800.0, 2989800.0, -1759400.0),
    5: (1.8734, -0.58085, 3.579, -66.29, 559.56, -2914.1, 9510.6, -17808.0, 16726.0, -5539.5),
    6: (-0.96775, 0.29722, -9.9659, 103.71, -658.17, 2623.2, -6587.4, 10017.0, -8343.0, 2910.7),
    7: (-41.116, -1.1442, 1.4215, -1.0577, 0.75537, -0.7598, 0.76406, -0.47855, 0.15422, -0.019717),
    8: (-4.8549, -0.67796, 1.0556, -1.3505, 1.3444, -1.0084, 0.53154, -0.1815, 0.035776, -0.0030859),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.557, None),  # 1
    (2.167, 0.529, 1.5444),
    (-4.021, 0.028, None),
    (INF, 0.506, None),  # 4: stop
    (-1.886, 0.606, 1.5444),  # 5
    (-0.664, 0.242, None),
    (1.874, 0.276, 1.64),
    (0.632, 0.328, None),
    (INF, 0.21, 1.5168),
    (INF, 0.162, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644644B2/table-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
lens = build(ROWS, angle=42.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
