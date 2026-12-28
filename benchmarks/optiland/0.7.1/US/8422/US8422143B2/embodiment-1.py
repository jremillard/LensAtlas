"""US8422143B2/embodiment-1: wide-angle lens, 12 elements, 25.69 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 25.69 / 4.1
HALF_FIELD = 54.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.423, 3.0, (1.83481, 42.7)),  # 1
    (30.589, 11.0, None),
    (56.395, 7.0, (1.73077, 40.5)),
    (27.48, 16.17, None),
    (-112.052, 2.5, (1.618, 63.4)),  # 5
    (44.248, 5.16, None),
    (60.515, 11.92, (1.744, 44.9)),
    (-39.126, 2.5, (1.83481, 42.7)),
    (-109.767, 5.0, None),
    (INF, 3.0, (1.5168, 64.2)),  # 10
    (INF, 19.37, None),
    (55.742, 6.0, (1.64769, 33.8)),
    (-25.052, 1.2, (1.7725, 49.6)),
    (-173.995, 3.2, None),
    (INF, 9.38, None),  # 15: stop
    (29.809, 7.4, (1.497, 81.6)),
    (-121.824, 1.2, (1.8061, 33.3)),
    (22.145, 9.0, (1.48749, 70.4)),
    (-35.199, 1.3, None),
    (-651.902, 1.2, (1.83481, 42.7)),  # 20
    (30.413, 7.4, (1.58913, 61.2)),
    (-100.773, 62.007502, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.088e-05, -4.936e-09, 1.22e-12),
    4: (0.0, 7.529e-06, -2.475e-09, -3.269e-11),
    22: (0.0, 5.796e-06, 2.608e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8422143B2/embodiment-1")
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
