"""US9618728B2/example-3: camera lens, 13 elements, 51.52 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.52 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (375.2254, 1.26, (1.84666, 23.78)),  # 1
    (23.3466, 6.5, (1.59522, 67.74)),
    (-59.022, 0.1, None),
    (24.8839, 4.08, (1.80139, 45.45)),
    (-326.0736, 1.6, None),  # 5
    (-78.7848, 1.1, (1.8061, 40.73)),
    (20.0, 2.44, None),
    (-47.5574, 0.94, (1.51742, 52.43)),
    (36.2908, 2.3, (1.95906, 17.47)),
    (203.5816, 9.0, None),  # 10
    (799.6875, 3.15, (1.92286, 20.88)),
    (-45.9662, 2.87, None),
    (INF, 13.74, None),  # 13: stop
    (213.1091, 2.1, (1.6968, 55.53)),
    (-50.7251, 0.1, None),  # 15
    (112.3316, 3.78, (1.72916, 54.68)),
    (-27.653, 0.95, (1.80809, 22.76)),
    (29.9784, 1.5, None),
    (35.0475, 3.32, (1.91082, 35.25)),
    (-95.51, 1.7, None),  # 20
    (-74.9946, 1.0, (1.62588, 35.7)),
    (42.5944, 2.8, None),
    (-26.0464, 2.0, (1.54814, 45.79)),
    (-27.02, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),  # 25
    (INF, 24.78, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (-0.62821627, -1.7637048e-05, 6.516786e-06, -8.1435e-07, 3.0593328e-08, 1.6007133e-09, -1.3524488e-11, 9.9873108e-12, -1.1358488e-14, -2.4655584e-13, -7.3640883e-15, -2.0534193e-15, 1.6500754e-16, 7.2270563e-17, -5.2359779e-18),
    7: (-0.17890874, -4.2940231e-05, 1.1385319e-05, -3.6643862e-06, 1.2945255e-07, 2.7952458e-08, -1.4141157e-09, -2.9480815e-10, -1.011681e-11, 6.5937178e-12, -3.5391243e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618728B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
