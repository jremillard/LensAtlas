"""US20200012073A1/embodiment-1: camera lens, 14 elements, 86.53 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 86.53 / 1.24
HALF_FIELD = 14.04

ASPHERES = {  # surface: conic constant, A4, A6, A8
    8: (0.0, -2.2875e-06, -2.1286e-10, 2.6709e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.655, 15.57, (1.618, 63.4)),  # 1
    (-149.456, 3.0, (1.72047, 34.7)),
    (112.469, 14.36, None),
    (67.332, 5.75, (1.92286, 20.9)),
    (141.236, 0.3, None),  # 5
    (39.868, 11.43, (1.497, 81.5)),
    (200.86, 6.51, None),
    (75.484, 2.5, (1.85478, 24.8)),
    (27.701, 10.68, None),
    (INF, 4.51, None),  # 10: stop
    (-85.831, 1.5, (1.85478, 24.8)),
    (33.313, 9.5, (1.883, 40.8)),
    (-68.563, 2.28, None),
    (-48.43, 1.7, (1.54072, 47.2)),
    (58.169, 1.0, (1.60401, 20.8)),  # 15
    (77.751, 6.95, (1.95375, 32.3)),
    (-77.751, 1.64, None),
    (204.839, 7.0, (1.95375, 32.3)),
    (-48.06, 2.2, (1.62004, 36.3)),
    (97.164, 5.4, None),  # 20
    (-52.101, 1.65, (1.68893, 31.1)),
    (237.864, 0.15, None),
    (97.826, 4.0, (1.90043, 37.4)),
    (-370.202, 14.91, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle):
    lens = Optic("US20200012073A1/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
