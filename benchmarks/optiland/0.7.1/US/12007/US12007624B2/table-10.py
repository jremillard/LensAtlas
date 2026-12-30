"""Camera lens, 6 elements, 16.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 4.05036

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.8739, -4.321e-05, -9.0268e-07, -3.8833e-09, -1.1919e-10, 7.538e-13),
    2: (-1.3323, -0.0001046, -1.4299e-06, -8.5481e-09, -3.3189e-10, 5.3462e-12),
    7: (-0.6865, -5.8408e-05, -1.0418e-07, 1.9624e-09, -1.9554e-11, 5.3093e-14),
    8: (1.4328, 1.1649e-05, -2.1344e-08, 2.4572e-09, -1.8437e-11, 7.5619e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.4843, 3.812, 1.81),  # 1
    (10.0405, 3.39, None),
    (INF, 1.698, None),
    (-36.0351, 0.95, 1.85),
    (24.775, 5.09, 1.62),  # 5
    (-17.7366, 0.15, None),
    (25.8358, 5.62, 1.59),
    (-15.3185, 0.15, None),
    (9.1487, 5.16, 1.5),
    (47.8223, 0.95, 1.63),  # 10
    (6.02, 3.5, None),
    (INF, 0.95, 1.52),
    (INF, 4.1, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12007624B2/table-10")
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
