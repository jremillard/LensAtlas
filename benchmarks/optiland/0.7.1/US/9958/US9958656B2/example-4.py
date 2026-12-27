"""US9958656B2/example-4: wide-angle lens, 18 elements, 7.14 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 7.14 / 2.88
HALF_FIELD = 57.345

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.0, 2.7, (1.72916, 54.68)),  # 1
    (23.294, 4.61, None),
    (15.303, 3.0, (1.497, 81.61)),
    (7.04, 7.74, None),
    (29.056, 1.5, (1.7725, 49.6)),  # 5
    (13.182, 6.86, None),
    (-80.091, 1.15, (1.497, 81.61)),
    (43.856, 0.15, None),
    (23.035, 2.69, (1.90366, 31.32)),
    (51.336, 11.72, None),  # 10
    (48.901, 0.7, (1.91082, 35.25)),
    (18.59, 3.75, (1.59551, 39.24)),
    (-39.293, 9.7, None),
    (INF, 1.1, None),  # 14: stop
    (-130.484, 1.97, (1.497, 81.61)),  # 15
    (-19.063, 0.15, None),
    (-50.921, 0.7, (1.90366, 31.32)),
    (56.454, 0.1, None),
    (30.992, 2.0, (1.8081, 22.76)),
    (-250.664, 1.04, None),  # 20
    (-24.263, 0.95, (1.883, 40.76)),
    (-143.209, 6.3, None),
    (17.086, 2.28, (1.497, 81.61)),
    (40.405, 0.15, None),
    (17.368, 0.7, (1.7859, 44.2)),  # 25
    (10.435, 5.51, (1.497, 81.54)),
    (-312.041, 0.58, None),
    (22.554, 5.3, (1.497, 81.54)),
    (-18.597, 0.15, None),
    (-50.357, 0.7, (1.6968, 55.53)),  # 30
    (10.5, 7.3, (1.497, 81.61)),
    (-17.212, 0.0, None),
    (-17.212, 1.0, (1.58913, 61.15)),
    (-97.678, 15.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.713, -1.53844e-05, 1.54e-07, -5.67341e-10, 1.06505e-12, -8.3117e-16),
    4: (-1.609, 4.52714e-05, 4.84524e-07, -4.37664e-09, 1.81465e-11, -4.19363e-14),
    23: (0.0, 8.1754e-05, 6.49637e-07, 7.35251e-10, 1.30349e-11, 0.0),
    24: (0.0, 1.47109e-04, 7.88511e-07, 5.6594e-09, -1.38973e-11, 0.0),
    34: (0.0, 9.13377e-05, 6.1052e-07, -9.20991e-09, 1.55621e-10, -8.73252e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-4")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
