"""US7777974B2/example-2: camera lens, 11 elements, 62 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 62 / 3.05
HALF_FIELD = 19.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (77.161, 1.2, (1.6228, 57.03)),  # 1
    (21.083, 4.36, None),
    (26.415, 4.45, (1.834, 37.17)),
    (-94.687, 1.59, None),
    (23.149, 2.88, (1.603, 65.47)),  # 5
    (74.335, 1.19, None),
    (-116.105, 1.2, (1.72825, 28.46)),
    (20.056, 2.92, None),
    (INF, 4.47, None),  # 9: stop
    (-38.008, 1.2, (1.78472, 25.68)),  # 10
    (155.775, 3.83, (1.795, 45.3)),
    (-28.126, 0.2, None),
    (317.461, 2.26, (1.816, 46.63)),
    (-61.987, 1.5, None),
    (-209.108, 1.84, (1.84666, 23.78)),  # 15
    (-71.146, 1.2, (1.6968, 55.52)),
    (30.031, 13.06, None),
    (51.485, 5.55, (1.6228, 57.03)),
    (-102.566, 3.38, (1.84666, 23.78)),
    (-155.457, 38.008007, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.0513, -3.3372e-06, -4.3043e-09, 9.7535e-11, -5.9305e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7777974B2/example-2")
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
