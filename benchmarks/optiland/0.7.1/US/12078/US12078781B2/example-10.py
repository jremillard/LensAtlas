"""US12078781B2/example-10: camera lens, 10 elements, 31.74 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 31.74 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-111.2778, 1.5, (1.85135, 40.1)),  # 1
    (15.0001, 3.32, None),
    (17.8218, 3.16, (1.64769, 33.79)),
    (-32.0694, 3.4, None),
    (INF, 4.2, None),  # 5: stop
    (-13.0001, 1.73, (1.9515, 29.83)),
    (-17.6666, 1.61, None),
    (-31.898, 1.0, (1.86966, 20.02)),
    (45.563, 5.39, (1.497, 81.54)),
    (-11.7704, 0.1, None),  # 10
    (-384.0512, 4.37, (1.816, 46.62)),
    (-15.591, 1.5, None),
    (161.2653, 2.91, (1.98613, 16.48)),
    (-39.4883, 0.71, (1.744, 44.79)),
    (15.0, 12.81, None),  # 15
    (89.7975, 4.95, (1.58913, 61.13)),
    (-16.2054, 1.1, (2.00069, 25.46)),
    (-114.7094, 18.39, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.001622, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.5935826e-04, -1.412891e-05, 2.8218522e-07, -2.6627837e-09, -2.3801046e-11, 7.932879e-13, -4.9898881e-15),
    2: (0.0, 4.6606745e-04, -1.2208651e-05, 6.7455835e-08, 4.9251921e-09, -1.0524455e-10, -8.3715968e-13, 2.9261964e-14),
    6: (0.0, 3.4710853e-04, -1.7100394e-06, -6.8000733e-08, -2.279791e-09, 5.677105e-11, -1.1018988e-13, -5.4663709e-15),
    7: (0.0, 4.8983577e-04, 6.3200612e-07, -5.6743247e-08, -1.2213018e-09, 2.6993023e-11, 6.4314244e-14, -2.2385052e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-10")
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
