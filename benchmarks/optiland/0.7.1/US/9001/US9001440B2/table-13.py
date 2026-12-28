"""US9001440B2/table-13: camera lens, 10 elements, 55 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 55 / 2.9
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-81.299, 1.5, (1.7725, 49.6)),  # 1
    (27.396, 2.86, None),
    (34.199, 5.93, (1.816, 46.6)),
    (-58.425, 0.85, None),
    (32.187, 11.94, (1.59282, 68.6)),  # 5
    (-20.59, 1.2, (1.51823, 59)),
    (34.747, 4.0, None),
    (INF, 2.17, None),  # 8: stop
    (-18.484, 1.2, (1.6727, 32.2)),
    (50.94, 3.85, (1.497, 81.6)),  # 10
    (-40.406, 0.2, None),
    (125.989, 3.33, (1.7725, 49.6)),
    (-27.185, 2.8, None),
    (149.524, 1.2, (1.48749, 70.4)),
    (34.408, 4.98, None),  # 15
    (-207.621, 3.73, (1.80518, 25.5)),
    (-31.184, 1.34, None),
    (-27.722, 1.2, (1.80518, 25.5)),
    (-78.969, 36.004171, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 8.295e-06, 1.541e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001440B2/table-13")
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
