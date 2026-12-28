"""US9201219B2/table-17: camera lens, 11 elements, 89.86 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 89.86 / 2.87
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2254.961, 2.0, (1.6516, 58.4)),  # 1
    (42.516, 15.53, None),
    (52.658, 8.5, (1.72916, 54.7)),
    (-473.334, 2.63, None),
    (106.175, 5.47, (1.497, 81.6)),  # 5
    (-198.05, 8.69, None),
    (-238.065, 1.45, (1.59551, 39.2)),
    (34.324, 4.41, (1.80518, 25.5)),
    (67.445, 6.9, None),
    (INF, 6.25, None),  # 10: stop
    (-43.265, 1.4, (1.71736, 29.5)),
    (45.438, 8.08, (1.48749, 70.4)),
    (-54.875, 0.25, None),
    (69.236, 6.25, (1.80139, 45.5)),
    (-80.649, 5.68, None),  # 15
    (INF, 1.5, (1.53172, 48.8)),
    (50.628, 4.96, None),
    (156.419, 4.38, (1.8061, 33.3)),
    (-115.982, 3.0, None),
    (-427.329, 1.45, (1.72342, 38)),  # 20
    (152.155, 74.688874, None),
]

ASPHERES = {  # surface: K, A4
    3: (0.0, -9.26e-08),
    15: (0.0, 1.535e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-17")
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
