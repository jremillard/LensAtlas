"""US9977220B2/example-2: camera lens, 10 elements, 40 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 40 / 2.3
HALF_FIELD = 23.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 4.0, None),
    (-56.35, 2.5, (1.59522, 67.7)),
    (28.8, 5.26, None),
    (30.255, 6.72, (1.85478, 24.8)),  # 5
    (-89.027, 5.3, None),
    (-40.225, 1.5, (1.85478, 24.8)),
    (22.434, 7.35, (1.59522, 67.7)),
    (-52.004, 1.3, None),
    (INF, 1.11, None),  # 10: stop
    (25.152, 8.15, (1.59522, 67.7)),
    (-42.481, 4.35, None),
    (-25.73, 2.0, (1.6134, 44.3)),
    (19.639, 6.34, (1.59522, 67.7)),
    (-184.458, 0.15, None),  # 15
    (40.933, 4.55, (1.84666, 23.9)),
    (367.01, 15.35, None),
    (-16.588, 2.5, (1.65412, 39.7)),
    (-135.429, 0.15, None),
    (49.956, 5.23, (1.90366, 31.3)),  # 20
    (506.948, 7.72, None),
    (INF, 1.0, (1.51, 63)),
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.75209e-05, -3.68607e-08, -2.01974e-11, 5.43609e-14, -1.30678e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9977220B2/example-2")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
