"""US7227699B2/table-2: camera lens, 16 elements, 4 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 4 / 1.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (218.665, 2.1, (1.8061, 33.3)),  # 1
    (51.75, 7.19, (1.496999, 81.5)),
    (-238.257, 0.2, None),
    (49.649, 5.36, (1.48749, 70.2)),
    (1735.093, 0.2, None),  # 5
    (39.329, 3.68, (1.603112, 60.6)),
    (82.119, 0.9, None),
    (53.938, 0.85, (1.834, 37.2)),
    (7.604, 4.0, None),
    (-33.829, 0.75, (1.834, 37.2)),  # 10
    (28.446, 0.38, None),
    (15.201, 4.11, (1.84666, 23.9)),
    (-17.513, 0.7, (1.834, 37.2)),
    (59.344, 41.2, None),
    (INF, 7.2, None),  # 15: stop
    (-87.147, 0.65, (1.882997, 40.8)),
    (14.785, 2.78, (1.761821, 26.5)),
    (-662366.462, 0.5, None),
    (13.005, 3.7, (1.583126, 59.4)),
    (75.297, 0.8, (1.698947, 30.1)),  # 20
    (16.037, 1.62, None),
    (82.352, 2.01, (1.712995, 53.9)),
    (-36.622, 8.94, None),
    (27.666, 2.22, (1.603112, 60.6)),
    (-100.169, 0.2, None),  # 25
    (22.681, 0.8, (1.84666, 23.9)),
    (12.326, 3.59, (1.48749, 70.2)),
    (-65.795, 3.07, None),
    (INF, 0.43, (1.5168, 64.2)),
    (INF, 2.05, (1.55232, 63.4)),  # 30
    (INF, 0.83, None),
    (INF, 17.5, (1.51633, 64.1)),
    (INF, 0.5, (1.55671, 58.6)),
    (INF, 1.493421, None),
]

ASPHERES = {  # surface: K, A4, A6
    19: (-1.00377, 9.32334e-06, 9.77943e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7227699B2/table-2")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
