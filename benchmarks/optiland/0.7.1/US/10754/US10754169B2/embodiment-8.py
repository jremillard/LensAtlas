"""US10754169B2/embodiment-8: camera lens, 15 elements, 82.88 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 82.88 / 1.45
HALF_FIELD = 14.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (91.265, 7.42, (1.5927, 35.3)),  # 1
    (653.117, 0.15, None),
    (51.322, 6.97, (1.72916, 54.7)),
    (110.069, 3.93, None),
    (145.278, 1.8, (1.65412, 39.7)),  # 5
    (35.535, 5.09, None),
    (78.889, 7.48, (1.59522, 67.7)),
    (-122.377, 1.2, (1.65412, 39.7)),
    (163.38, 18.44, None),
    (133.86, 1.2, (1.69895, 30.1)),  # 10
    (29.462, 8.54, (1.8515, 40.8)),
    (376.721, 2.49, None),
    (INF, 1.5, None),  # 13: stop
    (242.353, 1.0, (1.72825, 28.5)),
    (36.565, 6.41, None),  # 15
    (-57.835, 1.0, (1.59551, 39.2)),
    (42.485, 5.49, (1.92286, 20.9)),
    (-947.299, 2.0, None),
    (64.985, 7.9, (1.804, 46.6)),
    (-45.493, 1.2, (1.85478, 24.8)),  # 20
    (133.263, 1.73, None),
    (440.703, 6.19, (1.91082, 35.3)),
    (-42.161, 1.4, (1.5927, 35.3)),
    (39.851, 7.24, (1.8322, 40.1)),
    (-350.28, -0.05, None),  # 25
    (INF, 38.18, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (171.721, 3.2727e-06, -2.07042e-10, 4.15642e-12, -3.82721e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-8")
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
