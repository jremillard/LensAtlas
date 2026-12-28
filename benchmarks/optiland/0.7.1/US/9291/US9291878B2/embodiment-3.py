"""US9291878B2/embodiment-3: camera lens, 14 elements, 41.65 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 41.65 / 1.24
HALF_FIELD = 14.7082

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.9668, 4.7625, (2.001, 29.1)),  # 1
    (-290.7305, 0.2, None),
    (32.2785, 4.0478, (1.883, 40.8)),
    (41.467, 2.7005, None),
    (894.6902, 1.0, (1.6727, 32.2)),  # 5
    (24.8858, 6.3655, None),
    (INF, 4.8735, None),  # 7: stop
    (-24.3216, 1.0, (1.76182, 26.6)),
    (239.0976, 6.5092, (1.7725, 49.6)),
    (-26.8385, 1.3534, None),  # 10
    (-22.9479, 1.0, (1.7552, 27.5)),
    (-62.9382, 4.5963, (2.001, 29.1)),
    (-29.8302, 0.3, None),
    (40.7956, 5.3255, (1.7725, 49.5)),
    (-446.8495, 1.7998, None),  # 15
    (143.5616, 1.0, (1.7495, 35)),
    (27.3081, 7.7138, None),
    (28.1145, 2.3541, (1.7725, 49.6)),
    (35.5098, 3.1143, None),
    (29.6193, 3.9836, (1.62262, 58.2)),  # 20
    (495.2475, 0.8, None),
    (42.4051, 1.3337, (1.61293, 37)),
    (20.5442, 3.5857, None),
    (53.3904, 4.9531, (1.91082, 35.2)),
    (-37.7765, 1.0084, (1.68893, 31.2)),  # 25
    (109.7238, 15.1191, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -9.65376e-07, 6.71575e-09, -1.3364e-10, 1.24173e-12, -6.02517e-15, 1.46685e-17, -1.41585e-20),
    20: (0.0, -2.62182e-06, 1.20313e-09, -1.20966e-10, 1.83438e-12, -1.45822e-14, 5.71708e-17, -8.81636e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291878B2/embodiment-3")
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
