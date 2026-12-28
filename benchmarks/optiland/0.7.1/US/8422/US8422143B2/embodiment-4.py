"""US8422143B2/embodiment-4: wide-angle lens, 15 elements, 25.67 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 25.67 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.443, 3.0, (1.83481, 42.7)),  # 1
    (28.278, 15.06, None),
    (55.215, 3.3, (1.7725, 49.6)),
    (37.141, 0.2, (1.52972, 42.7)),
    (26.856, 6.88, None),  # 5
    (37.116, 2.8, (1.58913, 61.2)),
    (24.641, 0.2, (1.52972, 42.7)),
    (25.017, 13.1, None),
    (-86.709, 14.18, (1.80459, 46.5)),
    (-24.67, 2.5, (1.834, 37.3)),  # 10
    (INF, 7.05, (1.73596, 43)),
    (-41.739, 5.6, None),
    (INF, 3.0, (1.90366, 31.3)),
    (INF, 19.0, None),
    (46.534, 5.16, (1.69181, 30.5)),  # 15
    (-26.627, 3.5, (1.69306, 48.4)),
    (93.069, 2.0, None),
    (INF, 10.27, None),  # 18: stop
    (26.36, 6.44, (1.4586, 90.2)),
    (-67.028, 1.5, (1.8061, 33.3)),  # 20
    (21.733, 7.27, (1.48749, 70.4)),
    (-31.808, 0.3, None),
    (-841.652, 1.5, (1.83481, 42.7)),
    (28.353, 5.78, (1.58913, 61.2)),
    (-94.711, 60.461018, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.548e-05, 2.528e-08, -1.908e-11),
    8: (0.0, 1.846e-05, -3.342e-08, -4.296e-11),
    25: (0.0, 6.347e-06, -3.052e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8422143B2/embodiment-4")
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
