"""US12078781B2/example-8: camera lens, 9 elements, 30.53 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.53 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-32.116, 1.52, (1.85135, 40.1)),  # 1
    (19.2455, 3.12, None),
    (16.4031, 2.73, (1.95906, 17.47)),
    (-343.6089, 3.0, None),
    (INF, 4.2, None),  # 5: stop
    (-13.6458, 1.44, (1.9515, 29.83)),
    (-15.0001, 0.5, None),
    (-39.1819, 1.0, (2.1042, 17.02)),
    (27.8315, 7.1, (1.497, 81.54)),
    (-11.6736, 0.1, None),  # 10
    (3882.5693, 4.58, (1.755, 52.32)),
    (-15.0, 1.5, None),
    (32.6851, 0.7, (1.95375, 32.32)),
    (15.0001, 13.01, None),
    (114.7218, 1.11, (1.90043, 37.37)),  # 15
    (15.0206, 4.0, (1.95906, 17.47)),
    (51.3398, 22.55, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.052316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.0098274e-03, -3.6799338e-05, 1.2419018e-06, -3.4763597e-08, 6.6909886e-10, -7.4169785e-12, 3.5051332e-14),
    2: (0.0, 1.0030225e-03, -2.6520142e-05, 2.7913087e-07, 1.6248232e-08, -9.6237487e-10, 2.1280573e-11, -1.7683301e-13),
    6: (0.0, 2.7638047e-04, -3.9704334e-06, 4.9361998e-07, -2.6734232e-08, 4.8348746e-10, 9.3699637e-15, -6.8028293e-14),
    7: (0.0, 4.9755792e-04, -2.1885206e-06, 4.1050351e-07, -1.8544479e-08, 2.704501e-10, 7.8257645e-13, -3.9625027e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-8")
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
