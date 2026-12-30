"""Wide-angle lens, 4 elements, 2.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.513871

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-23.3304, 0.047508, -0.023724, 0.0073202, -0.0011078, 6.2072e-05, 0.0, 0.0),
    2: (-35.6759, 0.02304, -0.016866, 0.0085915, -0.0018247, 5.2246e-05, 1.7201e-05, 0.0),
    4: (18.9378, -0.24388, 1.8928, -20.612, 108.57, -282.29, 267.82, 0.0),
    5: (0.0, 0.15537, 0.41888, -3.1657, 11.137, -24.321, 30.163, -16.886),
    6: (0.0, 0.60416, -0.4641, 0.27616, 0.29481, -0.39695, 0.30777, -0.073135),
    7: (-3.1911, -0.16516, 0.077029, 0.047889, -0.1995, 0.17413, -0.046544, 0.0),
    8: (-3.2837, -0.29937, 0.15168, -0.13671, 0.05654, -0.0053485, -0.00079041, 0.0),
    9: (-4.9882, -0.12502, 0.032407, -0.0071373, 0.00073659, -3.126e-05, 4.5765e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.7379, 0.5871, 1.64),  # 1
    (-3.2131, 0.6018, None),
    (INF, 0.0889, None),
    (-7.2264, 0.7187, 1.55),
    (-0.9828, 0.2942, None),  # 5
    (-0.9562, 1.0286, 1.55),
    (-0.7466, 0.05, None),
    (1.8371, 0.5102, 1.67),
    (0.7099, 0.3105, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.5527, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11073678B2/table-19")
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
lens = build(ROWS, angle=48.98)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
