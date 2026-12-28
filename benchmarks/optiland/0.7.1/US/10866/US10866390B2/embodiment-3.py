"""US10866390B2/embodiment-3: camera lens, 13 elements, 87 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 87 / 1.24
HALF_FIELD = 13.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (123.907, 5.8, (1.6968, 55.5)),  # 1
    (282.514, 0.5, None),
    (46.588, 13.03, (1.497, 81.5)),
    (142.77, 0.5, None),
    (42.0, 14.0, (1.497, 81.5)),  # 5
    (592.891, 0.5, None),
    (201.583, 2.5, (1.66565, 35.6)),
    (28.485, 13.54, None),
    (INF, 9.33, None),  # 9: stop
    (-44.951, 1.6, (1.66565, 35.6)),  # 10
    (38.698, 1.0, (1.60401, 24.2)),
    (50.034, 8.54, (1.95375, 32.3)),
    (-55.045, 1.79, None),
    (-42.891, 1.6, (1.6398, 34.5)),
    (35.224, 8.16, (1.804, 46.6)),  # 15
    (-112.457, 1.5, None),
    (111.302, 9.19, (1.816, 46.6)),
    (-44.595, 2.0, (1.6727, 32.1)),
    (117.419, 4.92, None),
    (-80.743, 2.0, (1.58313, 59.4)),  # 20
    (79.203, 0.85, None),
    (63.004, 6.44, (1.883, 40.8)),
    (-391.644, 13.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.09691e-07, -4.75026e-11, 1.80169e-14, -1.39805e-17, 0.0),
    16: (0.0, 2.05426e-06, -3.50634e-09, 2.50733e-11, -7.38892e-14, 8.38707e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10866390B2/embodiment-3")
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
