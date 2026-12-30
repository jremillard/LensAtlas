"""Wide-angle lens, 5 elements, 1.653 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.741256

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (10.0, 0.27406, -0.19504, 0.13392, -0.041791, 0.0035189, 0.0, 0.0, 0.0, 0.0),
    3: (-22.0, 0.89952, -1.9148, 31.481, -314.36, 1817.3, -5823.4, 9768.0, -6615.4, 0.0),
    5: (-10.624, 0.096907, -1.1679, 10.549, -50.233, 83.762, 0.0, 0.0, 0.0, 0.0),
    6: (-1.5927, 0.36301, -5.9742, 32.717, -104.69, 191.9, -190.89, 79.398, 0.0, 0.0),
    7: (-51.0, 0.45108, -7.3428, 30.429, -72.6, 97.77, -70.13, 21.504, 0.0, 0.0),
    8: (-2.2896, 0.5151, -4.2748, 13.45, -25.213, 27.949, -16.85, 4.2512, 0.0, 0.0),
    9: (-23.0, 0.2861, -0.41953, 0.28936, 0.052322, -0.10323, 0.0, 0.0, 0.0, 0.0),
    10: (-0.98897, -0.50558, 2.6576, -7.9804, 15.262, -18.509, 13.654, -5.5, 0.91772, 0.0),
    11: (-10.0, -0.42727, 0.30015, -0.11654, -0.1754, 0.21659, -0.09333, 0.015771, 0.0, 0.0),
    12: (-2.876, -0.50509, 0.71524, -0.73217, 0.50464, -0.23263, 0.070166, -0.013151, 0.001366, -5.8206e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.869, None),  # 1
    (-15.664, 0.511, 1.5444),
    (2.458, 0.358, None),
    (INF, -0.005, None),  # 4: stop
    (4.622, 0.819, 1.5444),  # 5
    (-0.86, 0.06, None),
    (-45.412, 0.21, 1.661),
    (4.321, 0.129, None),
    (-1.852, 0.986, 1.5444),
    (-0.921, 0.096, None),  # 10
    (1.161, 0.417, 1.661),
    (0.659, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.292, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11487083B2/embodiment-3")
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
lens = build(ROWS, angle=59.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
