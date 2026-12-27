"""US7068440B1/example-4: camera lens, 10 elements, 7.91 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 7.91 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.577, 1.2, (1.84666, 23.78)),  # 1
    (27.047, 3.731, None),
    (INF, 16.069, (1.84666, 23.78)),
    (INF, 0.1, None),
    (74.524, 2.31, (1.497, 81.61)),  # 5
    (-68.367, 0.1, None),
    (28.918, 2.489, (1.72916, 54.67)),
    (-228.521, 1.0, None),
    (147.163, 0.8, (1.8061, 40.72)),
    (9.12, 3.716, None),  # 10
    (-16.948, 0.8, (1.72916, 54.67)),
    (42.631, 0.1, None),
    (21.656, 2.09, (1.84666, 23.78)),
    (-43.102, 14.024, None),
    (INF, 9.402, (1.84666, 23.78)),  # 15
    (INF, 0.0001, None),
    (INF, 20.319, None),  # 17: stop
    (17.93, 14.393, (1.58913, 61.25)),
    (115.918, 0.1, None),
    (18.794, 4.944, (1.497, 81.61)),  # 20
    (-23.675, 1.044, None),
    (-32.079, 0.8, (1.62017, 24.01)),
    (24.977, 1.304, None),
    (34.024, 12.925, (1.53048, 55.72)),
    (2087.16, 7.52, None),  # 25
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.006, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.6161613e-06, 4.7486136e-07, 6.650166e-10, 2.5798836e-10, 3.3913668e-22),
    18: (0.0, -1.4332058e-05, -5.9081345e-08, 4.5921757e-10, -2.5118972e-11, 1.9996924e-13),
    23: (0.0, 9.3863801e-05, 9.1807861e-07, -7.5793945e-09, 3.9187865e-11, 1.877642e-12),
    24: (0.0, -1.5625831e-05, 9.6102058e-07, -3.9124586e-08, 9.0973752e-10, -8.4517278e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7068440B1/example-4")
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
