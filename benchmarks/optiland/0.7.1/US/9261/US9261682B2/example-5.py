"""US9261682B2/example-5: camera lens, 15 elements, 40.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 40.8 / 2.88
HALF_FIELD = 14.775

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.0042, 3.0, (2.00069, 25.46)),  # 1
    (70.9827, 7.1, (1.497, 81.54)),
    (-380.7077, 0.15, None),
    (57.857, 6.4, (1.497, 81.54)),
    (430.3072, 1.159, None),  # 5
    (195.2492, 4.6, (2.001, 29.13)),
    (-53.3154, 1.6, (1.70154, 41.24)),
    (25.5454, 2.7, (1.92286, 18.9)),
    (33.9351, 5.37, None),
    (-40.0762, 1.5, (1.8061, 40.92)),  # 10
    (71.8286, 42.677, None),
    (INF, 1.25, None),  # 12: stop
    (23.9404, 4.94, (1.73077, 40.5)),
    (82.8711, 0.58, None),
    (23.2683, 5.0, (1.497, 81.54)),  # 15
    (152.1455, 1.4, (1.90366, 31.32)),
    (17.4316, 1.22, None),
    (17.2959, 5.35, (1.497, 81.54)),
    (243.7126, 0.15, None),
    (21.5646, 4.0, (1.58313, 59.38)),  # 20
    (-441.2009, 1.743, None),
    (-112.2889, 1.2, (1.72903, 54.04)),
    (17.4561, 4.86, None),
    (49.0253, 1.2, (1.6393, 44.87)),
    (24.3386, 2.608, None),  # 25
    (44.0591, 5.1, (1.762, 40.1)),
    (-55.1131, 31.586, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.4266, -2.9932e-05, -1.1345e-07, -5.3515e-10),
    21: (0.0, 1.5155e-05, -8.0327e-08, 7.3673e-11),
    23: (-1.0346, 1.2152e-05, -2.2375e-08, -1.6219e-11),
    24: (0.0, -3.3317e-07, 0.0, 0.0),
    25: (-0.9997, -2.8738e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261682B2/example-5")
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
