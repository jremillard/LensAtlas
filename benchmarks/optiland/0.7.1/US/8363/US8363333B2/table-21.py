"""US8363333B2/table-21: camera lens, 12 elements, 60.76 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 60.76 / 2.9
HALF_FIELD = 19.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.299, 1.5, (1.8208, 42.7)),  # 1
    (25.912, 3.783, None),
    (80.43, 4.143, (1.72916, 54.7)),
    (-91.355, 0.1, None),
    (94.26, 2.302, (1.60311, 60.7)),  # 5
    (323.327, 2.5, None),
    (82.011, 1.5, (1.58267, 46.6)),
    (23.851, 5.349, None),
    (-26.712, 1.5, (1.70154, 41.2)),
    (24.642, 8.404, (1.8061, 40.7)),  # 10
    (-28.553, 15.019, None),
    (INF, 16.08, None),  # 12: stop
    (131.268, 3.671, (1.497, 81.6)),
    (-45.191, 0.1, None),
    (42.81, 5.274, (1.60311, 60.7)),  # 15
    (-39.214, 1.5, (1.84666, 23.8)),
    (-136.258, 1.809, None),
    (58.12, 1.5, (1.6935, 53.2)),
    (21.01, 4.458, None),
    (100.0, 1.5, (1.7725, 49.6)),  # 20
    (40.457, 1.717, None),
    (27.706, 2.406, (1.80518, 25.5)),
    (39.459, 39.566004, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.709e-06, -6.964e-10, 3.503e-11, -1.789e-14),
    18: (0.0, -9.601e-07, -1.336e-08, 9.001e-11, -2.465e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-21")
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
