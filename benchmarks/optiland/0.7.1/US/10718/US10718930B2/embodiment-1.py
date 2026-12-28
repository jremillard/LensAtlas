"""US10718930B2/embodiment-1: wide-angle lens, 13 elements, 20.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 20.5 / 1.45
HALF_FIELD = 46.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (280.047, 2.32, (1.60311, 60.6)),  # 1
    (24.883, 17.51, None),
    (-99.771, 1.88, (1.788, 47.4)),
    (47.733, 1.09, None),
    (52.034, 1.55, (1.89286, 20.4)),  # 5
    (25.001, 10.58, (1.74, 28.3)),
    (116.448, 0.23, None),
    (38.596, 9.98, (1.9165, 31.6)),
    (-92.636, 4.6, None),
    (58.094, 5.8, (1.85026, 32.3)),  # 10
    (-46.62, 1.49, (1.60342, 38)),
    (19.625, 5.08, None),
    (-76.613, 1.3, (1.65412, 39.7)),
    (76.613, 0.2, None),
    (26.45, 6.53, (1.497, 81.5)),  # 15
    (-60.404, 2.22, None),
    (INF, 7.32, None),  # 17: stop
    (-19.091, 3.99, (1.48749, 70.2)),
    (-15.527, 1.65, (1.84666, 23.8)),
    (-44.569, 0.2, None),  # 20
    (100.123, 8.3, (1.618, 63.4)),
    (-28.402, 0.19, None),
    (-116.747, 6.01, (1.854, 40.4)),
    (-33.943, 38.32, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 7.67939e-05, -2.49717e-05, 8.06146e-06, -1.20624e-06, 1.12499e-07, -6.71315e-09, 2.432e-10, -4.17725e-12, -2.99427e-14, 2.55967e-15, -1.91367e-17, -9.63712e-19, 2.34031e-20, -1.63231e-22),
    8: (-2.548, -1.50859e-05, 6.88677e-06, -2.56182e-06, 5.14663e-07, -6.24564e-08, 3.92487e-09, -3.11678e-11, -9.30826e-12, 8.49317e-14, 4.26623e-14, -1.87343e-15, -2.18804e-17, 2.848e-18, -4.76121e-20),
    23: (0.0, 0.0, -1.19705e-05, 0.0, -2.93407e-09, 0.0, -6.98369e-12, 0.0, -1.35994e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10718930B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
