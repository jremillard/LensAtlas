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
EPD = 4.0525

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.9421, -2.7746e-05, -9.5168e-07, -6.1404e-09, -8.5528e-11, 6.4854e-13),
    2: (-3.3719, -2.4279e-05, -1.4894e-06, -1.8092e-08, -8.8118e-11, 3.62e-12),
    7: (-0.417, -8.6229e-05, -8.9364e-08, 1.6333e-09, -1.6762e-11, 4.3791e-14),
    8: (0.0049, 8.5305e-05, 1.4644e-08, 1.9477e-09, -1.2161e-11, 5.134e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.5436, 3.7869, 1.81),  # 1
    (9.93, 3.4294, None),
    (INF, 1.7586, None),
    (-39.7055, 0.95, 1.85),
    (24.476, 5.0672, 1.62),  # 5
    (-17.9424, 0.15, None),
    (25.3715, 5.4673, 1.59),
    (-15.5242, 0.15, None),
    (9.3452, 5.2608, 1.5),
    (55.3539, 0.95, 1.63),  # 10
    (6.0617, 3.5, None),
    (INF, 0.95, 1.52),
    (INF, 3.6102, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12007624B2/table-7")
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
