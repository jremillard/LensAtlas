"""US9261682B2/example-4: camera lens, 15 elements, 40.8 mm, f/2.88. Optiland 0.7.1.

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
HALF_FIELD = 14.835

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.3745, 6.7, (1.48749, 70.23)),  # 1
    (785.6394, 0.15, None),
    (48.6755, 2.3, (1.90366, 31.32)),
    (34.6475, 1.86, None),
    (34.8467, 9.88, (1.43875, 94.93)),  # 5
    (1099.201, 0.8, None),
    (127.356, 5.35, (1.91082, 35.25)),
    (-47.2895, 1.6, (1.734, 51.47)),
    (20.9985, 3.05, (1.92286, 20.88)),
    (29.4558, 5.31, None),  # 10
    (-37.3953, 1.5, (1.834, 37.16)),
    (84.4109, 38.742, None),
    (INF, 1.25, None),  # 13: stop
    (24.9309, 4.5, (1.744, 44.78)),
    (129.7204, 0.15, None),  # 15
    (21.1517, 4.21, (1.43875, 94.93)),
    (58.6483, 1.4, (1.90366, 31.32)),
    (16.9308, 1.23, None),
    (17.1435, 4.54, (1.497, 81.54)),
    (96.2764, 0.15, None),  # 20
    (22.1865, 3.87, (1.59201, 67.02)),
    (-161.5787, 2.0, None),
    (-77.5338, 1.2, (1.72903, 54.04)),
    (15.3397, 5.824, None),
    (138.5435, 1.2, (1.74077, 27.79)),  # 25
    (59.4845, 4.044, None),
    (59.3614, 5.14, (1.70154, 41.24)),
    (-36.9207, 30.495, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (1.2214, -3.5419e-05, -5.2461e-08, -6.2408e-10, 6.4572e-12),
    22: (0.0, 2.0286e-05, 5.8252e-08, -3.9011e-10, 8.5884e-12),
    23: (0.0, -2.7251e-05, 8.4374e-07, -1.2333e-08, 6.9429e-11),
    24: (-1.5489, -1.2515e-06, 8.8028e-07, -1.5441e-08, 1.015e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261682B2/example-4")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
