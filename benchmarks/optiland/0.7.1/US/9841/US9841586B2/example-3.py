"""US9841586B2/example-3: camera lens, 7 elements, 25.71 mm, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 25.71 / 1.74
HALF_FIELD = 22.8143

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.3474, 4.8241, (1.90366, 31.3)),  # 1
    (95.3193, 3.5, None),
    (51.307, 1.2, (1.48749, 70.4)),
    (9.2256, 13.5, None),
    (-19.4346, 1.0, (1.6355, 23.9)),  # 5
    (51.7527, 1.1622, None),
    (INF, 0.0, None),  # 7: stop
    (86.2971, 4.8292, (1.72916, 54.7)),
    (-15.8366, 0.2, None),
    (32.5486, 7.0547, (1.5338, 55.6)),  # 10
    (-21.7061, 1.9, None),
    (-90.7955, 1.4, (1.6355, 23.9)),
    (14.573, 7.2076, None),
    (42.2409, 5.7677, (1.92119, 24)),
    (-49.7139, 14.2545, None),  # 15
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 0.999831, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.669e-05, 0.0, 0.0, 0.0),
    10: (0.0, -1.28009e-05, -8.00822e-08, 0.0, 0.0),
    12: (0.0, -6.90258e-06, -7.04833e-08, 3.07942e-10, -4.21582e-13),
    13: (0.0, -3.69945e-05, -1.61692e-07, -3.62657e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9841586B2/example-3")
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
