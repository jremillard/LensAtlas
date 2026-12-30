"""Wide-angle lens, 4 elements, 1.049 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.476818

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (13.463, 1.6614, -6.197, 38.458, -183.66, 594.6, -999.73, 603.67, -46.717, 652.64),
    3: (4.463, 2.4259, -24.024, 1025.0, -24528.0, 313920.0, -2095600.0, 6066700.0, 1437700.0, -32156000.0),
    5: (-167.14, 0.21874, 5.7987, -102.37, 1263.9, -9318.6, 23028.0, -3046.7, 1104800.0, 19340000.0),
    6: (-95.748, -3.1332, 11.688, -41.794, 99.136, -132.06, 70.335, 6.3024, 4.0469, 8.4498),
    7: (-6.2768, 0.058158, -0.81868, 3.3175, -10.898, 20.808, -19.49, 6.4154, 0.012094, 0.38235),
    8: (-1.1497, 1.4686, -4.2281, 11.008, -27.988, 46.604, -40.885, 14.449, -0.013932, -0.052195),
    9: (-2.0876, -1.1647, 10.324, -35.015, 65.347, -72.213, 43.972, -11.184, 0.036173, 0.05998),
    10: (-3.6064, -1.2976, 6.8932, -12.875, 12.599, -6.8734, 1.9542, -0.21381, 0.0015127, -0.0012645),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.429, None),  # 1
    (2.942, 0.223, 1.6153),
    (0.898, 0.206, None),
    (INF, 0.013, None),  # 4: stop
    (6.204, 0.904, 1.5444),  # 5
    (1.227, 0.072, None),
    (0.463, 0.952, 1.5444),
    (-0.606, 0.172, None),
    (-0.308, 0.298, 1.67),
    (-0.489, 0.191, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.379, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11366293B2/embodiment-1")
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
lens = build(ROWS, angle=51.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
