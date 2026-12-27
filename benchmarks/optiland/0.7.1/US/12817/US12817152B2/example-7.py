"""US12817152B2/example-7: camera lens, 9 elements, 32.965 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 32.965 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-473.47809, 0.735, (1.7135, 29.33)),  # 1
    (40.52199, 1.5, (1.883, 39.22)),
    (965.9754, 1.25, None),
    (INF, 6.13, None),  # 4: stop
    (17.23046, 3.402, (1.883, 39.22)),  # 5
    (-89.84092, 0.635, (1.64279, 34.09)),
    (16.66219, 4.414, None),
    (-8.90819, 0.675, (1.80301, 25.53)),
    (-12.4609, 0.51, None),
    (-250.19955, 7.877, (1.66439, 59.46)),  # 10
    (-15.31979, 0.1, None),
    (21.09066, 2.5, (1.7645, 49.1)),
    (19.91608, 11.226, None),
    (-22.48832, 0.875, (1.85025, 30.05)),
    (-89.98829, 0.1, None),  # 15
    (170.30051, 4.02, (1.883, 39.22)),
    (-198.91407, 7.073, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    8: (0.0, 5.4876153e-04, 1.4268764e-06, -2.8104553e-08, 4.9031829e-10, -2.6659289e-12, -1.5757015e-15, 1.4452845e-16, 7.1441029e-18),
    9: (0.0, 4.5087995e-04, 5.7842391e-07, -9.201946e-09, -1.0791537e-10, 2.7416215e-13, 1.2724155e-14, 8.7941207e-17, -1.3495743e-18),
    12: (0.0, -1.4412786e-04, 3.7193169e-07, 8.4800504e-10, -6.3579827e-12, 1.3223662e-15, 6.6816311e-17, -1.4637539e-19, 0.0),
    13: (0.0, -1.4452076e-04, 3.443563e-07, 6.9124453e-10, -6.3056204e-12, 2.7955668e-15, 7.6555652e-17, -1.8628217e-19, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-7")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
