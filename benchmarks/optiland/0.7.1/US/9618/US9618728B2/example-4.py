"""US9618728B2/example-4: camera lens, 13 elements, 51.51 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.51 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (407.0539, 1.26, (1.84666, 23.78)),  # 1
    (21.9999, 6.14, (1.59522, 67.74)),
    (-56.5029, 0.1, None),
    (23.9551, 4.0, (1.7725, 49.47)),
    (-233.9538, 1.6, None),  # 5
    (-77.7, 1.1, (1.83441, 37.28)),
    (20.0, 2.44, None),
    (-64.1789, 0.94, (1.51742, 52.43)),
    (25.1498, 2.3, (2.00272, 19.32)),
    (61.722, 8.58, None),  # 10
    (224.9631, 3.15, (2.00272, 19.32)),
    (-47.2617, 2.87, None),
    (INF, 14.81, None),  # 13: stop
    (-46.6689, 2.1, (2.001, 29.13)),
    (-34.9986, 0.1, None),  # 15
    (62.1747, 3.94, (1.72916, 54.68)),
    (-23.4844, 0.95, (1.80809, 22.76)),
    (31.2044, 1.5, None),
    (36.7378, 3.07, (2.001, 29.13)),
    (-102.4158, 1.7, None),  # 20
    (-105.5617, 1.0, (1.84666, 23.78)),
    (36.7534, 2.8, None),
    (48.79, 2.4, (1.5168, 64.2)),
    (200.0, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),  # 25
    (INF, 24.26, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (1.4730542, -2.2999703e-05, -1.7559895e-06, -5.4519393e-06, 8.2498736e-07, -3.4850088e-08, -5.4610562e-09, 1.4387583e-10, 4.7713075e-11, 2.8085693e-12, -2.9992785e-13, -6.3489108e-14, -2.4604006e-16, 8.9980507e-16, -4.3024936e-17),
    7: (-1.36681482, -3.6110268e-05, 3.3043949e-05, -4.6527128e-06, 2.2954242e-07, 5.1865808e-08, -3.5539331e-09, -7.0922502e-10, 3.0550926e-11, 9.1698822e-12, -6.3291954e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618728B2/example-4")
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
