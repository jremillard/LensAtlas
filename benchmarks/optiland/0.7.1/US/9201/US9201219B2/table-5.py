"""US9201219B2/table-5: camera lens, 11 elements, 90.45 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 90.45 / 2.87
HALF_FIELD = 21.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (473.951, 2.0, (1.6968, 55.5)),  # 1
    (42.407, 15.52, None),
    (56.655, 7.09, (1.834, 37.3)),
    (617.022, 4.08, None),
    (81.434, 8.29, (1.497, 81.6)),  # 5
    (-137.766, 6.93, None),
    (-338.338, 1.45, (1.69895, 30)),
    (31.51, 5.32, (1.80518, 25.5)),
    (85.195, 5.88, None),
    (INF, 7.05, None),  # 10: stop
    (-39.794, 2.0, (1.7552, 27.5)),
    (67.154, 9.2, (1.497, 81.6)),
    (-37.583, 1.4, None),
    (50.849, 6.04, (1.80101, 40.9)),
    (-174.666, 5.68, None),  # 15
    (-4275.941, 1.5, (1.6727, 32.2)),
    (44.71, 5.16, None),
    (137.335, 5.35, (1.80518, 25.5)),
    (-73.119, 5.11, None),
    (-104.08, 1.45, (1.70154, 41.2)),  # 20
    (145.257, 66.757455, None),
]

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, 1.916e-06, -9.666e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-5")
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
