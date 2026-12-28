"""US9261682B2/example-7: camera lens, 15 elements, 40.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 40.8 / 2.88
HALF_FIELD = 14.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.4893, 6.86, (1.48749, 70.23)),  # 1
    (565.7563, 0.15, None),
    (49.6451, 2.0, (1.90366, 31.32)),
    (35.4454, 1.84, None),
    (35.6044, 10.25, (1.43875, 94.93)),  # 5
    (1710.8247, 1.0, None),
    (120.4454, 5.55, (1.91082, 35.25)),
    (-44.7712, 1.6, (1.734, 51.47)),
    (21.0744, 3.07, (1.92286, 20.88)),
    (29.6069, 4.91, None),  # 10
    (-36.2415, 1.5, (1.834, 37.16)),
    (86.6417, 38.494, None),
    (INF, 1.25, None),  # 13: stop
    (27.7712, 4.35, (1.744, 44.78)),
    (223.0077, 1.1, None),  # 15
    (22.9349, 3.89, (1.43875, 94.93)),
    (57.3117, 1.4, (1.90366, 31.32)),
    (17.2397, 4.25, (1.497, 81.54)),
    (62.1173, 0.15, None),
    (20.4824, 4.28, (1.59201, 67.02)),  # 20
    (-106.2208, 1.826, None),
    (-125.2693, 1.2, (1.72903, 54.04)),
    (16.2033, 6.757, None),
    (87.2011, 1.2, (1.78472, 25.68)),
    (41.6649, 4.804, None),  # 25
    (77.937, 4.43, (1.834, 37.16)),
    (-42.7999, 30.335, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (1.2982, -3.2411e-05, -4.4282e-08, -8.3773e-10, 5.0168e-12),
    21: (0.0, 2.4624e-05, 6.0342e-08, -7.2514e-10, 9.1331e-12),
    22: (0.0, -3.2217e-05, 9.1917e-07, -1.2951e-08, 7.1111e-11),
    23: (-1.6218, -2.7136e-06, 1.0068e-06, -1.6727e-08, 1.0766e-10),
    27: (1.0102, -7.9365e-07, -1.8224e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261682B2/example-7")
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
