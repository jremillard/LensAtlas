"""US8363333B2/table-24: camera lens, 13 elements, 91.86 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 91.86 / 2.9
HALF_FIELD = 20.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.345, 2.8, (1.7859, 43.9)),  # 1
    (32.682, 0.2, (1.52972, 42.7)),
    (31.959, 14.964, None),
    (235.757, 4.74, (1.72916, 54.7)),
    (-172.841, 0.5, None),  # 5
    (64.16, 5.58, (1.60311, 60.7)),
    (721.891, 3.8, None),
    (-8034.427, 1.8, (1.56384, 60.8)),
    (40.294, 10.761, None),
    (-47.886, 2.5, (1.70154, 41.2)),  # 10
    (45.43, 12.442, (1.83481, 42.7)),
    (-48.059, 18.494, None),
    (INF, 26.927, None),  # 13: stop
    (188.026, 5.213, (1.497, 81.6)),
    (-69.841, 0.1, None),  # 15
    (69.149, 7.326, (1.58913, 61.2)),
    (-57.687, 4.745, (1.84666, 23.8)),
    (-346.12, 2.5, None),
    (564.418, 1.9, (1.60562, 43.7)),
    (42.724, 3.83, None),  # 20
    (2782.398, 1.9, (1.788, 47.5)),
    (68.41, 1.977, None),
    (63.292, 4.649, (1.80518, 25.5)),
    (1242.526, 66.285679, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.084e-08, -2.757e-10, -1.998e-13, -5.903e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-24")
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
