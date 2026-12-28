"""US9632288B2/example-5: camera lens, 6 elements, 4.97 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.97 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.6846, 1.79993, (1.7725, 49.6)),  # 1
    (3.0989, 1.90007, None),
    (15.2582, 2.20002, (1.8061, 40.9)),
    (-31.9108, 0.93962, None),
    (INF, 0.75008, None),  # 5: stop
    (33.854, 1.16473, (1.9591, 17.5)),
    (9.9867, 0.50176, None),
    (-55.0, 2.59991, (1.883, 40.8)),
    (-6.0861, 0.10724, None),
    (7.269, 4.17639, (1.618, 63.3)),  # 10
    (-8.2021, 0.85007, None),
    (-7.4959, 0.85007, (1.9591, 17.5)),
    (-79.7461, 0.7, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 2.64199, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    3: (0.0, -5.9813455e-05, -2.1204534e-05, -2.5874152e-06, 2.8478921e-07),
    4: (0.0, 3.2449802e-04, 4.7307619e-05, -1.3569078e-06, 6.0244276e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632288B2/example-5")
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
