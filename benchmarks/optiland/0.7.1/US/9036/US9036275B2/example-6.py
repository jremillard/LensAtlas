"""US9036275B2/example-6: miniature camera lens, 5 elements, 3.57 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.57 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.555, 0.57, (1.5447, 56.2)),
    (-7.56, 0.05, None),
    (1000.0, 0.27, (1.6347, 23.9)),
    (2.506, 0.37, None),  # 5
    (3.427, 0.32, (1.6347, 23.9)),
    (3.343, 0.4, None),
    (-84.92, 0.76, (1.5447, 56.2)),
    (-1.072, 0.25, None),
    (-1.872, 0.42, (1.5305, 55.7)),  # 10
    (1.734, 0.27, None),
    (INF, 0.25, (1.5163, 64.1)),
    (INF, 0.377553, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.39938, -1.2568e-02, -3.2062e-02, -4.9203e-02, -8.6832e-03, -1.1797e-02, -7.2092e-02),
    3: (-18.775, -6.4618e-03, -1.1427e-01, 4.2607e-02, -6.9959e-02, -7.5511e-02, 1.2356e-01),
    4: (-30.0, 3.6362e-02, 9.5812e-02, -1.7117e-01, 5.2537e-02, 1.8428e-01, -8.3823e-02),
    5: (-8.5571, 8.1278e-02, 9.5732e-02, 3.0933e-02, -6.9323e-02, -9.1683e-02, 1.8502e-01),
    6: (-8.8698, -1.7474e-01, 5.9527e-02, 1.8891e-02, -4.812e-02, 7.2968e-02, -5.0146e-02),
    7: (-30.0, -8.3587e-02, -1.5216e-02, 1.1033e-02, 1.8902e-02, 4.8781e-03, -7.1767e-03),
    8: (30.0, -4.0714e-02, 4.2493e-02, -3.6558e-02, -3.2573e-03, 1.0522e-02, -2.2728e-03),
    9: (-3.7698, -2.5817e-02, 5.8619e-02, -2.0652e-02, -8.1155e-04, 1.4427e-03, -1.7503e-04),
    10: (-8.5287, -6.0026e-02, 1.8154e-02, 3.5971e-04, -4.0624e-04, -3.6965e-06, 4.7691e-06),
    11: (-11.337, -6.0468e-02, 1.8493e-02, -4.2647e-03, 3.8345e-04, -1.3223e-05, 9.7759e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9036275B2/example-6")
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
