"""US6999242B2/example-12: camera lens, 7 elements, 1 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.855, 0.21, (1.80238, 40.8)),  # 1
    (0.83, 0.31, None),
    (1.545, 0.29, (1.84666, 23.9)),
    (4.768, 2.57, None),
    (INF, 0.11, None),  # 5: stop
    (0.885, 0.43, (1.80238, 40.8)),
    (-5.079, 0.1, (1.698947, 30.1)),
    (0.72, 0.08, None),
    (2.21, 0.09, (1.698947, 30.1)),
    (0.944, 0.31, (1.603112, 60.6)),  # 10
    (-3.065, 0.87, None),
    (2.292, 0.21, (1.518229, 58.9)),
    (144.538, 0.43, None),
    (INF, 0.44, (1.51633, 64.1)),
    (INF, 0.288529, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.3, 1.1977e-01, 6.17069e-02, -1.61837e-01, 1.55951e-01, -4.47577e-02),
    6: (-0.069653, -6.61431e-02, -4.49055e-02, -6.81707e-02, -4.05399e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6999242B2/example-12")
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
