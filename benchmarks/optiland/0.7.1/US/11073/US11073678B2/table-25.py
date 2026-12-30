"""Wide-angle lens, 4 elements, 2.11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.522482

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-6.8651, 0.05364, -0.024023, 0.007056, -0.0011209, 7.1056e-05, 0.0, 0.0),
    2: (-35.6501, 0.02792, -0.022006, 0.011429, -0.0032859, 0.00046181, -2.4094e-05, 0.0),
    4: (18.9364, -0.122, 0.33876, -2.0485, 4.3005, -5.7356, 5.146, 0.0),
    5: (0.0, 0.022352, -0.50852, 3.2277, -10.985, 20.356, -20.225, 8.16),
    6: (0.0, 0.23449, -0.27867, 0.29778, 0.22, -0.47241, 0.28089, -0.060781),
    7: (-1.8616, 0.11179, -0.69193, 1.1772, -1.2014, 0.70601, -0.16416, 0.0),
    8: (-1.2418, -0.24249, 0.069167, 0.0096543, -0.024487, 0.0098264, -0.0012282, 0.0),
    9: (-4.5296, -0.098944, 0.034574, -0.010581, 0.0015575, -9.1089e-05, 1.7772e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.2332, 0.5355, 1.65),  # 1
    (-3.7103, 0.6298, None),
    (INF, 0.1068, None),
    (-6.3529, 0.6046, 1.55),
    (-1.6261, 0.4843, None),  # 5
    (-1.1909, 0.6905, 1.55),
    (-0.6731, 0.05, None),
    (1.5238, 0.4702, 1.67),
    (0.6943, 0.4267, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.5916, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-25")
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
lens = build(ROWS, angle=49.11)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
