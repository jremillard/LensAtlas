"""US9201219B2/table-76: camera lens, 10 elements, 90.05 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 90.05 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1237.863, 2.1, (1.8061, 40.7)),  # 1
    (42.391, 10.63, None),
    (60.652, 6.62, (1.8061, 33.3)),
    (-217.593, 3.03, None),
    (59.015, 9.0, (1.48749, 70.4)),  # 5
    (-111.786, 6.01, None),
    (-106.004, 2.32, (1.7495, 35.3)),
    (116.344, 4.65, None),
    (INF, 7.23, None),  # 9: stop
    (-34.53, 2.0, (1.68893, 31.2)),  # 10
    (205.036, 8.53, (1.497, 81.6)),
    (-34.186, 1.66, None),
    (164.19, 5.34, (1.80139, 45.5)),
    (-82.539, 5.5, None),
    (799.831, 2.08, (1.762, 40.1)),  # 15
    (54.121, 3.19, None),
    (61.84, 6.24, (1.8061, 33.3)),
    (-85.825, 5.78, None),
    (-67.931, 1.69, (1.6727, 32.2)),
    (131.352, 70.747995, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.54e-07, 3.276e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-76")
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
