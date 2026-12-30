"""Miniature camera lens, 4 elements, 4.229 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.93012

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2797, 0.0065522, -0.015398, 0.12197, -0.34843, 0.53559, -0.42031, 0.13626),
    3: (0.7034, -0.00604, 0.067426, -0.27188, 0.67107, -0.86524, 0.54634, -0.10163),
    4: (0.1197, 0.0056533, -0.037809, 0.33792, -0.29566, -0.10947, 0.63365, -0.045668),
    5: (-1.5737, -0.037367, 0.066576, -0.29776, 0.47819, 0.34924, -1.5035, 1.1364),
    6: (0.8045, -0.47684, -0.39853, 0.82541, -3.682, 5.4735, -5.6836, 1.9258),
    7: (-99.0, -0.32187, 0.14697, -0.32673, 0.69018, -0.67204, 0.52623, -0.15823),
    8: (-89.9476, -0.41196, 0.48668, -0.50309, 0.33139, -0.13026, 0.029911, -0.0030396),
    9: (-30.661, -0.27445, 0.25169, -0.21836, 0.11398, -0.034204, 0.0047202, -0.00013689),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2265, 0.4456, 1.537),  # 1
    (INF, 0.138, 1.537),  # 2: stop
    (2.7454, 0.466, None),
    (1.9709, 0.3395, 1.537),
    (2.1446, 0.4078, None),  # 5
    (-6.1834, 0.23, 1.622),
    (32.0136, 0.8055, None),
    (10.0805, 0.3073, 1.537),
    (2.596, 0.1831, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 0.4471, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10921557B2/table-5")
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
lens = build(ROWS, angle=23.985)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
