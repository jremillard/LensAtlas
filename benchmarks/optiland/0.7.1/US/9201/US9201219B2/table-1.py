"""US9201219B2/table-1: camera lens, 11 elements, 90.84 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 90.84 / 2.85
HALF_FIELD = 20.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (257.359, 2.0, (1.72916, 54.7)),  # 1
    (39.866, 15.59, None),
    (59.386, 6.62, (1.834, 37.3)),
    (469.064, 4.67, None),
    (73.257, 11.52, (1.48749, 70.4)),  # 5
    (-101.758, 6.38, None),
    (-386.499, 1.45, (1.6727, 32.2)),
    (34.721, 4.58, (1.84666, 23.8)),
    (74.798, 6.13, None),
    (INF, 6.23, None),  # 10: stop
    (-45.091, 2.0, (1.75211, 25)),
    (53.483, 9.2, (1.497, 81.6)),
    (-43.476, 2.9, None),
    (53.289, 6.2, (1.8045, 39.6)),
    (-139.359, 5.68, None),  # 15
    (917.77, 1.5, (1.6398, 34.6)),
    (42.729, 5.22, None),
    (120.465, 5.6, (1.80518, 25.5)),
    (-70.785, 4.17, None),
    (-78.286, 1.45, (1.72342, 38)),  # 20
    (144.24, 66.647369, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.69e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201219B2/table-1")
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
