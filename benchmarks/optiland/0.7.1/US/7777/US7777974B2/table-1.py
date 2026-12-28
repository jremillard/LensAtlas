"""US7777974B2/table-1: camera lens, 11 elements, 61 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 61 / 2.88
HALF_FIELD = 19.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.577, 1.6, (1.755, 52.29)),  # 1
    (20.99, 3.0, None),
    (25.493, 4.5, (1.816, 46.63)),
    (-131.416, 0.1, None),
    (22.565, 2.8, (1.6516, 58.54)),  # 5
    (56.814, 1.5, None),
    (638.364, 1.1, (1.62004, 36.3)),
    (17.844, 3.2, None),
    (INF, 4.0, None),  # 9: stop
    (-28.971, 1.0, (1.72825, 28.46)),  # 10
    (182.076, 4.8, (1.6968, 55.52)),
    (-25.71, 0.1, None),
    (527.863, 2.9, (1.717, 47.93)),
    (-49.997, 1.2, None),
    (-152.015, 2.5, (1.84666, 23.78)),  # 15
    (-29.039, 2.0, (1.804, 46.58)),
    (31.559, 6.5, None),
    (50.834, 6.5, (1.804, 46.58)),
    (-37.67, 2.0, (1.84666, 23.78)),
    (-145.491, 39.989285, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    17: (0.0, -2.4716e-06, -1.4235e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7777974B2/table-1")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
