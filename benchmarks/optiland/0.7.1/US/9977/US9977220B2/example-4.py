"""US9977220B2/example-4: camera lens, 11 elements, 25.2 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 25.2 / 2.3
HALF_FIELD = 35.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.51633, 64.1)),  # 1
    (INF, 2.0, None),
    (59.284, 2.5, (1.59522, 67.7)),
    (24.02, 9.43, None),
    (-439.473, 2.5, (1.497, 81.5)),  # 5
    (30.963, 24.57, None),
    (48.918, 6.86, (1.85478, 24.8)),
    (-167.692, 17.66, None),
    (-58.295, 1.5, (1.85478, 24.8)),
    (26.123, 7.14, (1.59522, 67.7)),  # 10
    (-42.77, 1.1, None),
    (INF, 0.47, None),  # 12: stop
    (23.514, 7.61, (1.497, 81.5)),
    (-65.975, 8.05, None),
    (-30.108, 2.0, (1.65412, 39.7)),  # 15
    (18.566, 5.89, (1.497, 81.5)),
    (453.844, 0.15, None),
    (33.973, 5.62, (1.80809, 22.8)),
    (-107.417, 14.2, None),
    (-24.817, 2.5, (1.834, 37.2)),  # 20
    (-62.995, 0.68, None),
    (35.061, 4.01, (1.90366, 31.3)),
    (47.048, 8.05, None),
    (INF, 1.0, (1.51, 63)),
    (INF, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.75477e-05, 1.13382e-08, -5.29848e-11, -1.45868e-13, 2.76845e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9977220B2/example-4")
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
