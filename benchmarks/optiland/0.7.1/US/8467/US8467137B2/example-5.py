"""US8467137B2/example-5: miniature camera lens, 5 elements, 3.81 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.779, 0.605, (1.535, 56.2)),
    (-4.255, 0.025, None),
    (5.162, 0.29, (1.614, 25.6)),
    (1.466, 0.36, None),  # 5
    (8.068, 0.46, (1.535, 56.2)),
    (7.62, 0.3, None),
    (-7.26, 0.66, (1.535, 56.2)),
    (-0.849, 0.16, None),
    (-3.179, 0.47, (1.535, 56.2)),  # 10
    (1.242, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.253, 2.267e-02, -3.731e-03, -8.286e-02, 0.0, 0.0, 0.0),
    3: (0.0, 8.325e-02, -2.496e-01, 9.927e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.343e-02, 6.164e-02, -2.495e-01, 2.337e-01, 0.0, 0.0),
    5: (-3.902, -3.845e-02, 3.828e-01, -6.47e-01, 5.49e-01, -1.653e-01, 0.0),
    6: (0.0, -1.472e-01, 5.881e-02, 4.979e-02, -4.81e-02, 1.32e-02, 0.0),
    7: (0.0, -1.657e-01, 4.461e-02, -9.158e-02, 4.907e-02, 4.102e-03, 0.0),
    8: (0.0, -1.068e-01, 1.447e-01, -1.734e-01, 4.856e-02, 5.291e-03, 0.0),
    9: (-3.631, -1.207e-01, 1.977e-01, -1.008e-01, 2.428e-02, -2.405e-03, 0.0),
    10: (0.0, 2.545e-02, -1.127e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-10.11, -8.615e-02, 4.142e-02, -1.612e-02, 3.7e-03, -4.699e-04, 2.528e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8467137B2/example-5")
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
