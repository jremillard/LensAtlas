"""Camera lens, 6 elements, 16.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 4.10132

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.2528, -1.9487e-05, -2.6375e-07, -2.4481e-09, -3.1091e-11, -5.3115e-14),
    2: (0.1072, 1.2436e-05, 1.3728e-07, -4.3608e-09, -1.3093e-10, 0.0),
    7: (-1.7194, -4.8597e-05, -1.2513e-07, -5.9151e-09, 1.3829e-10, -9.0245e-13),
    8: (4.479, 4.5741e-07, -6.9083e-08, -1.5e-09, 8.2123e-11, -5.6514e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.4959, 4.986, 1.81),  # 1
    (13.3889, 2.8819, None),
    (INF, 3.3938, None),
    (-23.8787, 0.9, 1.85),
    (42.0103, 4.7316, 1.62),  # 5
    (-13.5653, 0.15, None),
    (23.1403, 4.0529, 1.59),
    (-21.6504, 0.15, None),
    (9.0342, 3.7397, 1.5),
    (28.6906, 2.2803, 1.64),  # 10
    (5.9845, 3.5, None),
    (INF, 0.95, 1.52),
    (INF, 3.4969, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12007624B2/table-1")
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
lens = build(ROWS, angle=15.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
