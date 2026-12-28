"""US8363333B2/table-15: camera lens, 13 elements, 59.56 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 59.56 / 2.9
HALF_FIELD = 19.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.206, 1.9, (1.83481, 42.7)),  # 1
    (22.239, 0.2, (1.52972, 42.7)),
    (22.667, 5.515, None),
    (77.666, 4.295, (1.72916, 54.7)),
    (-89.706, 0.5, None),  # 5
    (38.075, 3.27, (1.60311, 60.7)),
    (94.651, 2.74, None),
    (1039.216, 1.2, (1.58913, 61.2)),
    (25.436, 5.15, None),
    (-29.797, 1.7, (1.70154, 41.2)),  # 10
    (25.978, 8.59, (1.83481, 42.7)),
    (-30.192, 11.62, None),
    (INF, 17.965, None),  # 13: stop
    (119.639, 3.433, (1.497, 81.6)),
    (-42.524, 0.1, None),  # 15
    (40.6, 4.626, (1.58913, 61.2)),
    (-40.743, 2.491, (1.84666, 23.8)),
    (-385.713, 1.7, None),
    (213.039, 1.3, (1.72342, 38)),
    (25.057, 2.576, None),  # 20
    (2489.843, 1.3, (1.60311, 60.7)),
    (41.33, 0.844, None),
    (35.297, 3.587, (1.80518, 25.5)),
    (259.291, 39.712997, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.098e-07, 1.105e-08, -5.748e-11, 1.008e-13, 5.344e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-15")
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
