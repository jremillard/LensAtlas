"""US10295799B2/example-14: camera lens, 4 elements, 6.42 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.42 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.5, 2.6, (1.804, 46.58)),  # 1
    (INF, 0.4, None),
    (-4.0654, 0.8, (1.6336, 23.61)),
    (5.8796, 0.5531, None),
    (INF, 0.45, None),  # 5: stop
    (140.1037, 2.3366, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (8.4389, 1.8, (1.7725, 49.6)),
    (INF, 0.1846, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 6.2334, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 3.7312088e-02, -1.4068658e-01, 2.788477e-01, -2.7744454e-01, 1.4038229e-01, -2.8019434e-02),
    6: (-1.0, -1.1951082e-02, 4.0934234e-02, -8.3459534e-02, 7.7858836e-02, -3.6132608e-02, 6.7218281e-03),
    7: (-1.0, -6.6417989e-03, 4.8931499e-03, -5.6035212e-03, 7.9882907e-04, 3.4577107e-04, -1.5064765e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-14")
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
