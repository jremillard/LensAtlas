"""US11841486B2/example-5: camera lens, 12 elements, 50.617 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 50.617 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-165.93122, 2.4, (1.56037, 43.68)),  # 1
    (76.27518, 8.339, None),
    (203.54358, 10.0, (1.59522, 67.73)),
    (-111.8701, 1.01, None),
    (56.7417, 5.365, (1.89286, 20.36)),  # 5
    (102.45084, 0.2, None),
    (44.31471, 10.25, (1.59522, 67.73)),
    (292.61942, 0.2, None),
    (32.8551, 8.595, (1.69253, 56.87)),
    (115.66155, 1.5, (1.78472, 25.68)),  # 10
    (31.63618, 2.819, None),
    (63.5266, 1.5, (1.89286, 20.36)),
    (23.88347, 7.0, None),
    (INF, 11.0, None),  # 14: stop
    (-16.3457, 2.837, (1.68948, 31.02)),  # 15
    (-22.88973, 0.2, None),
    (45.14005, 6.141, (1.90043, 37.37)),
    (-33.79047, 1.11, (1.70834, 29.58)),
    (33.2067, 1.12, None),
    (51.98052, 8.5, (1.90043, 37.37)),  # 20
    (-22.44701, 1.21, (1.60763, 37.24)),
    (-201.05993, 15.436, None),
    (INF, 2.85, (1.54763, 54.98)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, 3.1181867e-05, 1.4794096e-05, -2.8122797e-06, 8.9003214e-08, 6.9213577e-08, -8.7233682e-09, -8.179911e-10, 1.9725575e-10, 3.0890969e-12, -2.3953381e-12, 4.0298515e-14, 1.6625829e-14, -5.7273231e-16, -6.1842548e-17, 2.7969524e-18, 9.5479576e-20, -4.9925629e-21),
    16: (0.0, 2.6530803e-05, 1.5226995e-05, -3.5186055e-06, 2.0389209e-07, 7.3115649e-08, -1.1688257e-08, -5.0238456e-10, 1.9915512e-10, -2.4972651e-12, -1.7930323e-12, 6.6348784e-14, 9.1585232e-15, -4.648154e-16, -2.5090883e-17, 1.486908e-18, 2.8685321e-20, -1.8543937e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
