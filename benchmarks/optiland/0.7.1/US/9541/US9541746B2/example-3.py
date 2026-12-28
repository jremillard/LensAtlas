"""US9541746B2/example-3: camera lens, 13 elements, 35.32 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 35.32 / 1.45
HALF_FIELD = 31.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (313.955, 2.5, (1.60311, 60.6)),  # 1
    (32.83, 9.62, None),
    (-126.074, 4.9, (1.80809, 22.8)),
    (-48.795, 7.36, None),
    (-31.756, 1.9, (1.84666, 23.9)),  # 5
    (146.052, 3.17, (1.90366, 31.3)),
    (-165.231, 0.2, None),
    (555.263, 4.88, (1.804, 46.6)),
    (-55.357, 0.2, None),
    (72.569, 8.04, (1.59282, 68.6)),  # 10
    (-41.887, 0.99, None),
    (104.844, 3.25, (1.80809, 22.8)),
    (-163.599, 1.5, (1.7725, 49.6)),
    (36.729, 12.59, None),
    (INF, 0.8, None),  # 15: stop
    (88.618, 4.86, (1.883, 40.8)),
    (-66.425, 0.2, None),
    (-325.097, 1.3, (1.51742, 52.4)),
    (26.877, 8.06, None),
    (-19.484, 1.5, (1.80809, 22.8)),  # 20
    (129.08, 5.69, (1.804, 46.6)),
    (-34.326, 0.15, None),
    (-9537.864, 6.31, (1.854, 40.4)),
    (-30.333, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -5.36445e-06, -4.17964e-09, 1.64736e-11, -4.52672e-14, 3.32215e-17),
    14: (0.0, 1.66531e-06, 1.15469e-08, -9.85511e-11, 4.2039e-13, -6.27804e-16),
    24: (0.0, 4.43873e-06, -4.79289e-09, 3.43315e-11, -8.03719e-14, 7.93139e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541746B2/example-3")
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
