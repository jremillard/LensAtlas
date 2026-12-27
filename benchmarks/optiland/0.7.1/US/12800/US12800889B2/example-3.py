"""US12800889B2/example-3: camera lens, 13 elements, 87.5 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.5 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.682, 6.478, (1.84666, 23.8)),  # 1
    (318.773, 0.2, None),
    (50.234, 8.612, (1.59319, 67.9)),
    (-271.667, 1.2, (1.854779, 24.8)),
    (37.409, 4.817, None),  # 5
    (44.054, 6.278, (1.49782, 82.6)),
    (-2142.172, 2.737, None),
    (-369.42, 3.507, (1.92286, 20.9)),
    (-52.787, 1.1, (1.77047, 29.7)),
    (67.323, 12.555, None),  # 10
    (INF, 4.854, None),  # 11: stop
    (-34.128, 1.1, (1.72342, 38)),
    (306.831, 0.2, None),
    (92.9, 6.152, (1.83481, 42.7)),
    (-56.452, 4.41, None),  # 15
    (875.397, 9.115, (1.69343, 53.3)),
    (-26.311, 1.1, (1.85026, 32.4)),
    (-44.283, 17.472, None),
    (-132.378, 3.586, (1.84666, 23.8)),
    (-50.802, 1.6, (1.58887, 61.1)),  # 20
    (-371.956, 8.299, None),
    (-29.395, 1.6, (1.6935, 53.2)),
    (-86.978, 9.250677, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.22271e-06, -3.12823e-10, -1.96537e-12, 2.59367e-15),
    21: (0.0, -6.06022e-06, -5.54411e-09, -1.79582e-12, -6.81506e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12800889B2/example-3")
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
