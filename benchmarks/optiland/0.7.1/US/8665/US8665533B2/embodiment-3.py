"""US8665533B2/embodiment-3: camera lens, 5 elements, 6.56 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.56 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-753.587, 0.5, (1.513, 70.7)),  # 1
    (5.39, 1.749, None),
    (9.64, 1.713, (1.821, 24.1)),
    (13.934, 11.943, None),
    (INF, 0.0, None),  # 5: stop
    (3.903, 1.573, (1.755, 40.4)),
    (-28.822, 0.2, None),
    (10.671, 0.65, (1.821, 24.1)),
    (3.256, 5.433, None),
    (45.168, 1.615, (2.001, 25.5)),  # 10
    (-39.733, 2.952, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.690659, 2.135757e-05, -2.301943e-05, 7.822465e-07, -4.538396e-09),
    4: (-2.126241, -2.786926e-04, -3.334764e-05, 1.427914e-06, -2.839117e-08),
    6: (-0.705166, 1.467241e-03, 7.605664e-05, -1.743266e-06, 0.0),
    7: (-10.826915, 8.508508e-05, -3.353116e-05, 5.105271e-07, 0.0),
    8: (-0.545442, -6.052017e-03, 3.109667e-04, 0.0, 0.0),
    9: (-1.0, -3.853703e-04, 7.154881e-04, 9.064496e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8665533B2/embodiment-3")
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
