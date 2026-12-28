"""US9235025B2/example-2: camera lens, 12 elements, 35.88 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 35.88 / 1.45
HALF_FIELD = 31.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (165.189, 2.5, (1.72916, 54.7)),  # 1
    (35.993, 9.16, None),
    (-196.245, 4.4, (1.84666, 23.9)),
    (-61.179, 10.52, None),
    (-30.643, 1.9, (1.80809, 22.8)),  # 5
    (-402.16, 0.2, None),
    (136.859, 6.8, (1.854, 40.4)),
    (-48.859, 0.2, None),
    (109.645, 5.82, (1.72916, 54.7)),
    (-51.807, 0.9, None),  # 10
    (187.717, 2.4, (1.80809, 22.8)),
    (-185.275, 1.5, (1.7725, 49.6)),
    (40.799, 13.91, None),
    (INF, 0.8, None),  # 14: stop
    (73.09, 5.24, (1.83481, 42.7)),  # 15
    (-60.391, 1.3, (1.51742, 52.4)),
    (29.107, 7.48, None),
    (-23.041, 1.5, (1.80809, 22.8)),
    (154.263, 6.01, (1.883, 40.8)),
    (-32.463, 0.15, None),  # 20
    (326.57, 5.45, (1.7725, 49.6)),
    (-38.496, 38.77, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.21875e-06, 5.13741e-09, -2.05161e-11, 4.53067e-14, -4.0228e-17),
    13: (0.0, 1.91423e-06, 1.73656e-08, -8.83548e-11, 2.38442e-13, -1.93864e-16),
    22: (0.0, 2.93084e-06, -9.04798e-09, 7.06725e-11, -2.46566e-13, 3.02917e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235025B2/example-2")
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
