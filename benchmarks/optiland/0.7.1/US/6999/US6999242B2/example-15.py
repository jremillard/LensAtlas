"""US6999242B2/example-15: camera lens, 7 elements, 1 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.859, 0.23, (1.80238, 40.7)),  # 1
    (0.886, 0.35, None),
    (1.689, 0.38, (1.84666, 23.9)),
    (5.373, 2.98, None),
    (INF, 0.12, None),  # 5: stop
    (0.868, 0.4, (1.7433, 49.3)),
    (2.419, 0.11, (1.647689, 33.8)),
    (0.732, 0.12, None),
    (1.89, 0.09, (1.84666, 23.9)),
    (1.093, 0.33, (1.603112, 60.6)),  # 10
    (-3.344, 0.83, None),
    (2.445, 0.27, (1.48749, 70.2)),
    (-37.684, 0.45, None),
    (INF, 0.46, (1.51633, 64.1)),
    (INF, 0.384195, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.55665, 1.4761e-01, -2.95829e-02, 3.79213e-02, -5.88716e-02, 3.154797e-02),
    6: (-0.10239, -5.07761e-02, -3.18134e-02, -5.79304e-02, -2.08294e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6999242B2/example-15")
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
