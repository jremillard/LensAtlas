"""US10754169B2/embodiment-7: telephoto lens, 16 elements, 82.9 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 82.9 / 1.45
HALF_FIELD = 10.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.278, 8.01, (1.90366, 31.3)),  # 1
    (441.653, 1.34, None),
    (46.025, 6.32, (1.59522, 67.7)),
    (91.001, 1.93, None),
    (167.029, 1.8, (1.65412, 39.7)),  # 5
    (34.648, 5.17, None),
    (83.439, 8.8, (1.59522, 67.7)),
    (-63.374, 1.8, (1.65412, 39.7)),
    (68.327, 14.73, None),
    (73.217, 1.2, (1.7552, 27.5)),  # 10
    (26.079, 9.93, (1.8515, 40.8)),
    (1003.533, 2.5, None),
    (INF, 1.5, None),  # 13: stop
    (221.064, 1.0, (1.74, 28.3)),
    (36.374, 5.92, None),  # 15
    (-62.993, 1.0, (1.65412, 39.7)),
    (39.204, 4.79, (1.92286, 20.9)),
    (233.209, 2.0, None),
    (51.629, 8.16, (1.497, 81.5)),
    (-46.493, 1.2, (1.74077, 27.8)),  # 20
    (35.301, 6.34, (1.91082, 35.3)),
    (165.22, 0.23, None),
    (103.224, 7.51, (2.001, 29.1)),
    (-55.857, 1.4, (1.5927, 35.3)),
    (44.648, 6.71, (1.8322, 40.1)),  # 25
    (-630.797, 37.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-310.292, 3.88746e-06, 2.10533e-09, -1.64144e-12, 4.30538e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-7")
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
