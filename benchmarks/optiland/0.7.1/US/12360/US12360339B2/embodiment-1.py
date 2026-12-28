"""US12360339B2/embodiment-1: wide-angle lens, 9 elements, 18.2 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 18.2 / 2.9
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.307, 1.2, (1.60311, 60.6)),  # 1
    (9.978, 4.26, None),
    (30.342, 1.0, (1.48749, 70.2)),
    (12.124, 3.17, None),
    (28.492, 2.01, (1.83481, 42.7)),  # 5
    (-662.034, 5.01, None),
    (INF, 1.8, None),  # 7: stop
    (47.613, 5.77, (1.816, 46.6)),
    (-8.98, 0.91, (1.90366, 31.3)),
    (-16.902, 5.69, None),  # 10
    (-18.534, 0.92, (1.69895, 30.1)),
    (29.517, 4.4, (1.59282, 68.6)),
    (-35.692, 1.1, None),
    (-54.759, 2.1, (1.5311, 55.9)),
    (-34.782, 6.57, None),  # 15
    (-161.374, 4.59, (1.60311, 60.6)),
    (-34.257, 12.94, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 4.57136e-05, -1.97209e-06, 3.74538e-08, -4.12263e-10, 1.59769e-12),
    15: (0.0, 1.03365e-04, -1.108e-06, 1.95771e-08, -1.88559e-10, 6.52817e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12360339B2/embodiment-1")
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
