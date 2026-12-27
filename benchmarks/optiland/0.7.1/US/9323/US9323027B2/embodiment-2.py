"""US9323027B2/embodiment-2: miniature camera lens, 5 elements, 1.549 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.549 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.9234, 0.6, (1.773, 49.63)),  # 1
    (2.522, 2.263, None),
    (-4.7981, 2.0967, (1.636, 23.89)),
    (-2.9259, 0.4048, None),
    (INF, 0.246, None),  # 5: stop
    (-2.9309, 1.9436, (1.532, 55.86)),
    (-2.4897, 0.1, None),
    (2.6069, 1.8175, (1.532, 55.86)),
    (-1.7305, 0.0913, None),
    (-1.5532, 0.3713, (1.636, 23.89)),  # 10
    (-8.9034, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.6839, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.9e-03, 3e-04, -1e-04, 0.0),
    4: (0.0, 2.42e-02, -3.9e-03, 6e-04, 0.0),
    6: (10.2841, 5.39e-02, 8.64e-02, -1.868e-01, 2.585e-01),
    7: (0.4235, -4.5e-03, -7.8e-03, 1.5e-03, 5e-04),
    8: (-1.345, -1.6e-03, 1e-04, -7e-04, -4e-04),
    9: (-0.1493, 1.05e-02, 2.6e-03, 1.1e-03, 2e-04),
    10: (-0.3042, 1.29e-02, 8.1e-03, 1.6e-03, 4e-04),
    11: (0.0, 2e-02, 1.9e-03, 8e-04, -2e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323027B2/embodiment-2")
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
