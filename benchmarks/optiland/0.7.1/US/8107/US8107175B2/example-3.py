"""US8107175B2/example-3: camera lens, 5 elements, 18.7 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 18.7 / 2.83
HALF_FIELD = 38.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.2149, 1.6, (1.62263, 58.16)),  # 1
    (8.2339, 13.9292, None),
    (15.7751, 3.0, (1.804, 46.58)),
    (-219.6134, 3.8908, None),
    (INF, 2.7, None),  # 5: stop
    (-42.2996, 1.0, (1.68893, 31.07)),
    (9.6361, 3.5, (1.58913, 61.25)),
    (-20.3174, 8.6025, None),
    (81.0967, 1.93, (1.713, 53.88)),
    (-597.7366, 18.018471, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4013, 1.3658e-05, 1.6424e-07, -7.4563e-10, -2.8154e-12),
    8: (0.0, 1.0612e-04, 2.1756e-07, 2.7582e-08, -2.7836e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8107175B2/example-3")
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
