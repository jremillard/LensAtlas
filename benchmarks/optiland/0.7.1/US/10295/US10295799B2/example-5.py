"""US10295799B2/example-5: miniature camera lens, 4 elements, 6.7 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.7 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.7178, 2.6, (1.90366, 31.31)),  # 1
    (INF, 0.4, None),
    (-4.5497, 0.6, (1.6336, 23.61)),
    (4.2626, 0.4, None),
    (INF, 0.55, None),  # 5: stop
    (-5.1323, 0.9845, (1.53114, 55.44)),
    (-3.9711, 0.1, None),
    (2.6952, 0.9845, (1.53114, 55.44)),
    (INF, 0.2, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 4.0228, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.0317518e-02, -5.6176171e-02, 1.0368302e-01, -1.0766475e-01, 5.8215157e-02, -1.2952933e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -2.8059435e-02, 7.6316425e-02, -1.6668178e-01, 1.3927356e-01, -6.6113234e-02, 8.2047902e-03, 3.3686394e-04, 4.4418626e-04, 2.0987693e-04, -1.2399261e-05, -4.2417492e-05, -3.5757876e-05, -4.3789714e-05, -2.7674809e-05, 3.208482e-06, 4.6634626e-06, 2.1672013e-06, -1.4125527e-06),
    7: (-1.0, -9.6227148e-02, 4.3106121e-04, 9.4335772e-03, 9.1044415e-03, -1.4764977e-02, 3.272521e-03, 5.3705053e-05, 1.4807411e-05, -9.7801377e-06, -1.1255292e-05, -7.0888662e-06, -2.8267316e-06, -5.9104061e-07, -4.7439131e-07, 3.1717749e-08, -7.3304478e-08, -9.6322681e-09, 1.2252155e-08),
    8: (0.1600226, -9.1611838e-02, -9.0585039e-03, 3.3663072e-02, -1.7744225e-02, 2.1039139e-03, 3.3215051e-04, 6.4162667e-05, 4.7716297e-06, -1.7862674e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4573941.2, -2.1713754e-02, 2.939415e-02, -3.1919195e-02, 5.3639453e-03, 3.2377555e-03, -4.0406654e-05, -3.7748124e-04, -2.7536148e-04, 1.3033542e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-5")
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
