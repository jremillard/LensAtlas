"""Telephoto lens, 4 elements, 4.232 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.93148

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0576, -0.012762, -0.021151, 0.016782, -0.024137, 0.0071846, -0.0015325, 0.0),
    2: (-28.3241, 0.031977, -0.057865, 0.083184, -0.10469, 0.073509, -0.019755, 0.0),
    4: (0.328, -0.067136, -0.34551, 2.1253, -6.2494, 9.771, -6.2966, 0.0),
    5: (0.3446, -0.14229, -0.28744, 1.2418, -4.0581, 6.8061, -5.3201, 0.0),
    6: (1.0, -0.31293, -0.79039, 2.0954, -7.3127, 11.542, -9.3772, 0.0),
    7: (-46.8962, -0.12963, -0.23996, 0.4894, -0.62835, 0.67012, -0.26628, 0.0),
    8: (-3.0032, -0.087783, 0.10282, -0.039235, 0.0078333, -0.00084456, 4.5935e-05, -9.86e-07),
    9: (-30.9666, -0.12169, 0.062009, -0.023881, 0.0042808, -0.00039067, 1.822e-05, -3.5013e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3317, 0.6214, 1.537),  # 1
    (4.3172, 0.3788, None),
    (INF, 0.2622, None),
    (2.3086, 0.23, 1.537),
    (2.2785, 0.4669, None),  # 5
    (-4.2961, 0.23, 1.622),
    (-9.2442, 0.7684, None),
    (-2.0717, 0.3222, 1.537),
    (-10.6683, 0.1052, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 0.3848, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10921557B2/table-11")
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
lens = build(ROWS, angle=24.022)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
