"""US12663611B2/example-1: camera lens, 14 elements, 58.199 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 58.199 / 2.88
HALF_FIELD = 20.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.9676, 1.0, (1.816, 46.59)),  # 1
    (24.5834, 8.377, None),
    (39.1849, 3.877, (1.90366, 31.27)),
    (359.9017, 12.338, None),
    (80.4619, 1.0, (1.85026, 32.35)),  # 5
    (27.7147, 2.519, None),
    (270.1842, 2.882, (1.804, 46.6)),
    (-69.3419, 0.2, None),
    (30.8966, 6.189, (1.59319, 67.9)),
    (-36.3993, 0.2, None),  # 10
    (-50.2592, 1.0, (1.84666, 23.8)),
    (77.1654, 3.308, (1.816, 46.59)),
    (-73.3678, 1.136, None),
    (INF, 2.0, None),  # 14: stop
    (3039.8536, 1.0, (1.90366, 31.27)),  # 15
    (26.6247, 3.179, None),
    (-37.1406, 1.0, (1.72047, 34.71)),
    (105.9932, 0.237, None),
    (69.8034, 3.653, (1.94595, 17.98)),
    (-54.1523, 24.22, None),  # 20
    (285.7257, 6.48, (1.59319, 67.9)),
    (-41.9044, 0.362, None),
    (127.284, 4.094, (1.59349, 67)),
    (-137.618, 15.048, None),
    (-42.9609, 1.0, (1.80518, 25.45)),  # 25
    (61.3138, 0.2, None),
    (36.3529, 4.66, (1.48749, 70.31)),
    (95.2752, 18.238472, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -1.09713e-06, 2.87783e-09, -1.07908e-11, 1.5591e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12663611B2/example-1")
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
