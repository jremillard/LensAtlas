"""US9977220B2/example-1: camera lens, 11 elements, 33.35 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 33.35 / 2.3
HALF_FIELD = 28.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 2.0, None),
    (74.105, 2.5, (1.43875, 94.9)),
    (23.902, 8.81, None),
    (-257.986, 2.5, (1.497, 81.5)),  # 5
    (46.595, 14.2, None),
    (36.182, 7.07, (1.85478, 24.8)),
    (-358.222, 14.27, None),
    (-39.018, 1.5, (1.85478, 24.8)),
    (22.835, 7.08, (1.59522, 67.7)),  # 10
    (-49.957, 1.31, None),
    (INF, 0.49, None),  # 12: stop
    (27.871, 7.64, (1.59522, 67.7)),
    (-45.955, 7.26, None),
    (-26.107, 2.0, (1.65412, 39.7)),  # 15
    (21.324, 6.29, (1.59522, 67.7)),
    (-132.424, 3.64, None),
    (35.305, 6.75, (1.80809, 22.8)),
    (-127.887, 12.45, None),
    (-23.734, 2.5, (1.834, 37.2)),  # 20
    (-318.91, 0.68, None),
    (37.766, 4.46, (1.90366, 31.3)),
    (63.653, 7.99, None),
    (INF, 1.0, (1.51, 63)),
    (INF, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.76765e-05, -1.57841e-08, -2.15323e-11, -1.316e-13, 1.65866e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9977220B2/example-1")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
