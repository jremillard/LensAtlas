"""US8670194B2/embodiment-5: camera lens, 8 elements, 14 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 14 / 2.58
HALF_FIELD = 38.2841

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.0, 0.7, (1.60602, 57.4)),  # 1
    (7.0453, 2.5308, None),
    (10.6092, 1.6312, (1.834, 37.3)),
    (23.1487, 2.2104, None),
    (INF, 2.1, None),  # 5: stop
    (INF, 1.7567, None),
    (11.2799, 1.8165, (1.834, 37.3)),
    (18.9238, 2.5987, None),
    (-7.6599, 0.45, (1.80351, 25)),
    (-307.3545, 0.01, (1.56732, 42.8)),  # 10
    (-307.3545, 2.9638, (1.803, 46.5)),
    (-9.0988, 0.2, None),
    (23.0003, 2.928, (1.60602, 57.4)),
    (-18.2631, 1.6804, None),
    (-19.1459, 0.7, (1.684, 31.3)),  # 15
    (-47.6765, 14.62268, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.18e-04, 8.96e-06, -1.17e-07, 5.89e-10),
    2: (0.0, -3.26e-04, -2.44e-06, 3.94e-07, -7.49e-09),
    13: (0.0, -5.12e-05, -2.39e-06, 2.19e-08, -1.42e-10),
    14: (0.0, 1.34e-04, -1.58e-06, 2.67e-09, 2.13e-10),
    15: (3.54, 1.09e-04, 1e-07, 1.06e-08, 5.68e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670194B2/embodiment-5")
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
