"""US9977220B2/example-3: camera lens, 11 elements, 32.13 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 32.13 / 2.3
HALF_FIELD = 28.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 2.0, None),
    (57.936, 2.5, (1.43875, 94.9)),
    (20.805, 12.44, None),
    (-99.353, 2.5, (1.497, 81.5)),  # 5
    (32.6, 8.21, None),
    (31.904, 7.36, (1.85478, 24.8)),
    (-266.663, 12.81, None),
    (-37.469, 1.5, (1.85478, 24.8)),
    (21.828, 8.21, (1.59522, 67.7)),  # 10
    (-37.801, 0.71, None),
    (INF, 0.48, None),  # 12: stop
    (29.318, 8.75, (1.59522, 67.7)),
    (-50.014, 8.1, None),
    (-28.994, 2.0, (1.65412, 39.7)),  # 15
    (19.124, 6.59, (1.59522, 67.7)),
    (818.847, 0.19, None),
    (38.982, 5.76, (1.80809, 22.8)),
    (-97.219, 15.39, None),
    (-27.518, 2.5, (1.834, 37.2)),  # 20
    (-134.901, 0.15, None),
    (42.081, 4.46, (1.90366, 31.3)),
    (88.385, 11.39, None),
    (INF, 1.0, (1.51, 63)),
    (INF, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.63931e-05, -2.13156e-09, 9.75212e-11, -5.27212e-13, 7.10561e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9977220B2/example-3")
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
