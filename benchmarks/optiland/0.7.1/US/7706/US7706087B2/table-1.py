"""US7706087B2/table-1: camera lens, 8 elements, 51.61 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.61 / 1.44
HALF_FIELD = 23.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.3555, 5.0, (1.804, 46.57)),  # 1
    (158.715, 0.1, None),
    (27.3795, 5.5, (1.834807, 42.71)),
    (36.9003, 1.6, None),
    (45.7517, 1.6, (1.698947, 30.13)),  # 5
    (16.8163, 9.3, None),
    (INF, 7.7, None),  # 7: stop
    (-17.2554, 1.8, (1.755199, 27.51)),
    (-153.0397, 6.5, (1.754999, 52.32)),
    (-26.6098, 0.2, None),  # 10
    (-50.0504, 4.0, (1.834807, 42.71)),
    (-39.2206, 0.1, None),
    (169.3173, 0.1, (1.55281, 37.63)),
    (169.3173, 5.5, (1.729157, 54.68)),
    (-42.3874, 38.47577, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (1.0, -2.0184e-06, 7.702e-10, -9.5209e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7706087B2/table-1")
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
