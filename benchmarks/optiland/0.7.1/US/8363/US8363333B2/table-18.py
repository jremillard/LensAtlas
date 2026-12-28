"""US8363333B2/table-18: camera lens, 12 elements, 60.82 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 60.82 / 2.9
HALF_FIELD = 19.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.576, 1.224, (1.8208, 42.7)),  # 1
    (25.532, 4.063, None),
    (80.703, 4.43, (1.72916, 54.7)),
    (-79.909, 0.218, None),
    (123.519, 2.415, (1.60311, 60.7)),  # 5
    (-2577.765, 3.204, None),
    (117.431, 1.557, (1.54814, 45.8)),
    (23.18, 5.796, None),
    (-26.154, 1.5, (1.70154, 41.2)),
    (25.041, 8.421, (1.8061, 40.7)),  # 10
    (-27.642, 12.651, None),
    (INF, 15.813, None),  # 12: stop
    (107.579, 3.667, (1.497, 81.6)),
    (-45.015, 0.1, None),
    (43.03, 4.989, (1.60311, 60.7)),  # 15
    (-39.811, 1.647, (1.84666, 23.8)),
    (-162.408, 1.5, None),
    (95.461, 1.5, (1.7433, 49.2)),
    (20.135, 3.075, None),
    (256.417, 1.5, (1.6398, 34.6)),  # 20
    (67.162, 0.129, None),
    (27.136, 2.762, (1.80518, 25.5)),
    (47.599, 42.336382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.813e-06, 3.006e-09, 4.575e-12, 3.57e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-18")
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
