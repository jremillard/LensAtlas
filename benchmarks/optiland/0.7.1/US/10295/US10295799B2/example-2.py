"""US10295799B2/example-2: miniature camera lens, 4 elements, 6.89 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.89 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.2189, 3.0, (1.90366, 31.31)),  # 1
    (INF, 0.4, None),
    (-6.8992, 0.8, (1.6336, 23.61)),
    (5.1154, 0.3, None),
    (INF, 0.6784, None),  # 5: stop
    (-4.9519, 2.8119, (1.53114, 55.44)),
    (-4.2607, 0.2, None),
    (3.6119, 1.6, (1.53114, 55.44)),
    (INF, 0.2, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 3.6947, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0),
    4: (-1.0, 2.301282e-02, -5.349566e-02, 6.2747126e-02, -4.6701208e-02, 1.9487573e-02, -3.9298114e-03, 0.0, 0.0, 0.0),
    6: (-1.0, -1.012933e-02, 3.895073e-03, -6.0750918e-02, 5.2383744e-02, -2.762396e-02, 5.9093593e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -1.1950963e-01, 3.3578462e-02, -1.1159663e-02, 2.0327067e-02, -1.2577927e-02, 2.4106217e-03, 0.0, 0.0, 0.0),
    8: (0.1600226, -8.3331235e-02, -5.2844603e-02, 6.8327295e-02, -2.351166e-02, 1.4193003e-03, 5.2639704e-04, 2.3953478e-05, -2.280526e-05, -4.8311884e-07),
    9: (-370142.96, 2.2410789e-02, -5.9370939e-02, 2.7320217e-02, -5.8523204e-03, 3.9001183e-04, 4.430475e-05, -6.6061917e-06, -4.0295622e-07, 5.1459151e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-2")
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
