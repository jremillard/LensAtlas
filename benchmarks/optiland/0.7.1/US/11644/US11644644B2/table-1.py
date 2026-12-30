"""Miniature camera lens, 3 elements, 1.939 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.791429

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (1.2587, -0.78215, 19.663, -338.43, 3286.2, -19280.0, 69534.0, -150500.0, 179010.0, -89776.0),
    3: (70.634, -0.85688, 26.916, -584.88, 8027.3, -71243.0, 410810.0, -1486900.0, 3057800.0, -2709000.0),
    5: (-2.4859, -0.40915, 1.9288, -62.157, 560.35, -2928.2, 9437.1, -17644.0, 17571.0, -7444.1),
    6: (-2.2686, 0.08996, -10.761, 104.89, -657.53, 2622.4, -6588.4, 10022.0, -8328.1, 2877.7),
    7: (-2.3923, -1.068, 1.3857, -1.0792, 0.74759, -0.76779, 0.77212, -0.47724, 0.15399, -0.020039),
    8: (-3.2972, -0.66758, 1.0667, -1.3526, 1.344, -1.0078, 0.53199, -0.18148, 0.035288, -0.0029379),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.424, None),  # 1
    (2.308, 0.405, 1.5444),
    (-4.566, 0.019, None),
    (INF, 0.601, None),  # 4: stop
    (-1.048, 0.503, 1.5444),  # 5
    (-0.536, 0.1, None),
    (0.899, 0.239, 1.64),
    (0.465, 0.624, None),
    (INF, 0.21, 1.5168),
    (INF, 0.182, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11644644B2/table-1")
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
lens = build(ROWS, angle=41.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
