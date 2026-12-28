"""US9291878B2/embodiment-1: camera lens, 14 elements, 41.649 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 41.649 / 1.25
HALF_FIELD = 14.7086

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.9493, 4.5805, (2.00069, 25.5)),  # 1
    (-293.917, 0.4, None),
    (22.6864, 3.9287, (1.91082, 35.2)),
    (27.2253, 2.8623, None),
    (66.1463, 0.9, (1.71736, 29.5)),  # 5
    (19.536, 7.7799, None),
    (-32.8955, 0.85, (1.74077, 27.8)),
    (36.4452, 6.4341, (1.72916, 54.7)),
    (-38.9063, 1.9076, None),
    (-24.2257, 0.85, (1.738, 32.3)),  # 10
    (-251.2007, 4.8491, (1.91082, 35.2)),
    (-31.3299, 0.9, None),
    (INF, 1.0, None),  # 13: stop
    (36.0121, 4.9227, (1.7725, 49.5)),
    (-275.6687, 1.6999, None),  # 15
    (426.0338, 0.8, (1.64769, 33.8)),
    (24.441, 6.8852, None),
    (21.7148, 2.4522, (1.497, 81.6)),
    (26.4049, 2.5126, None),
    (32.7125, 3.1808, (1.7725, 49.5)),  # 20
    (265.8648, 0.6383, None),
    (59.2249, 0.9, (1.58144, 40.9)),
    (20.262, 2.8811, None),
    (41.2188, 5.4859, (1.91082, 35.2)),
    (-28.465, 0.9, (1.72047, 34.7)),  # 25
    (152.6425, 14.8989, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    14: (0.0, -8.82474e-07, -2.66575e-08, 6.28551e-10, -8.63242e-12, 7.02096e-14, -3.41463e-16, 9.61591e-19, -1.41336e-21, 8.03991e-25),
    20: (0.0, -2.65682e-06, 7.87795e-08, -3.97424e-09, 1.04942e-10, -1.57641e-12, 1.36945e-14, -6.66305e-17, 1.60419e-19, -1.29884e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291878B2/embodiment-1")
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
