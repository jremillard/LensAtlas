"""US9201219B2/table-13: camera lens, 11 elements, 90.12 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 90.12 / 2.85
HALF_FIELD = 21.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (313.004, 2.0, (1.83481, 42.7)),  # 1
    (42.89, 11.7, None),
    (56.534, 7.54, (1.8061, 33.3)),
    (1344.027, 5.18, None),
    (70.142, 7.26, (1.497, 81.6)),  # 5
    (-126.482, 7.85, None),
    (-253.61, 1.45, (1.6398, 34.6)),
    (33.519, 4.75, (1.80518, 25.5)),
    (74.839, 6.13, None),
    (INF, 6.64, None),  # 10: stop
    (-38.315, 1.4, (1.72825, 28.3)),
    (58.634, 9.66, (1.497, 81.6)),
    (-35.914, 0.75, None),
    (58.416, 7.25, (1.8061, 40.7)),
    (-183.734, 5.68, None),  # 15
    (2478.431, 1.55, (1.6398, 34.6)),
    (49.802, 4.9, None),
    (126.215, 5.57, (1.8061, 33.3)),
    (-69.406, 4.08, None),
    (-65.521, 1.45, (1.56883, 56)),  # 20
    (146.337, 69.091167, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.173e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-13")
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
