"""US7079325B2/example-2: camera lens, 8 elements, 1 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.024, 0.275, (1.7725, 49.77)),  # 1
    (1.575, 0.649, None),
    (INF, 1.788, (1.84666, 23.82)),
    (INF, 0.328, None),
    (-2.581, 0.22, (1.7545, 51.57)),  # 5
    (2.179, 0.515, (1.8266, 41.7)),
    (-3.195, 3.543, None),
    (INF, 0.028, None),  # 8: stop
    (1.691, 0.346, (1.59823, 36.07)),
    (8.006, 0.464, None),  # 10
    (-6.017, 0.22, (1.84666, 23.82)),
    (2.628, 0.028, None),
    (2.638, 0.585, (1.522, 52.2)),
    (-2.06, 0.731, None),
    (-2.445, 0.22, (1.84666, 23.82)),  # 15
    (-3.708, 0.028, None),
    (5.452, 0.435, (1.522, 52.2)),
    (-3.339, 1.912, None),
    (INF, 0.413, (1.5168, 64.2)),
    (INF, 0.138, None),  # 20
    (INF, 0.165, (1.5168, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.093e-01, -5.021e-02, 1.349e-02, -1.618e-03),
    2: (0.0, 1.206e-01, -1.066e-03, -1.712e-02, 5.968e-03),
    13: (0.0, -5.518e-02, -2.038e-03, -6.326e-03, 0.0),
    14: (0.0, 1.009e-03, 3.363e-03, -9.061e-03, 0.0),
    17: (0.0, -1.929e-02, 2.799e-02, -4.509e-02, 0.0),
    18: (0.0, -1.612e-02, 2.6e-02, -3.984e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7079325B2/example-2")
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
