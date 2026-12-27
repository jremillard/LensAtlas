"""US11061207B2/example-2: camera lens, 18 elements, 86.2 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 86.2 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (79.7794, 6.84, (2.00069, 25.46)),  # 1
    (194.7827, 1.27, None),
    (232.9476, 5.96, (1.497, 81.54)),
    (-312.7082, 0.15, None),
    (-1135.7417, 2.02, (1.53172, 48.84)),  # 5
    (44.9983, 6.37, None),
    (127.2853, 5.97, (1.90043, 37.37)),
    (-207.861, 0.97, None),
    (-128.4314, 1.79, (1.74077, 27.79)),
    (48.2624, 5.64, (1.883, 40.76)),  # 10
    (97.8177, 5.0, None),
    (INF, 21.39, None),  # 12: stop
    (118.3884, 3.78, (2.00069, 25.46)),
    (1218.4458, 0.15, None),
    (284.8631, 12.03, (1.497, 81.54)),  # 15
    (-39.9779, 1.57, (1.69895, 30.13)),
    (113.5527, 12.82, None),
    (-34.9997, 1.69, (1.51742, 52.43)),
    (-124.7515, 7.5, (1.90043, 37.37)),
    (-46.7505, 0.5, None),  # 20
    (122.4916, 9.91, (1.497, 81.54)),
    (-81.8724, 1.75, None),
    (114.9877, 12.68, (1.497, 81.54)),
    (-59.9139, 1.75, (1.76182, 26.52)),
    (-209.8556, 0.1, None),  # 25
    (160.4854, 6.18, (2.00272, 19.32)),
    (-155.379, 0.15, None),
    (-494.9657, 1.66, (1.6727, 32.1)),
    (39.9962, 4.01, (1.788, 47.37)),
    (48.9622, 5.21, None),  # 30
    (55.6542, 2.5, (1.80139, 45.45)),
    (42.8641, 33.37, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    31: (0.0, -1.7005325e-05, -3.4205951e-08, 2.2271113e-09, 2.1731201e-10, 5.6710648e-12, 3.4764702e-14, -3.4782158e-15, -1.9117822e-16, -6.037386e-18, -1.0223829e-19, 1.2480307e-21, 1.9081074e-22, 9.5601868e-24, 3.1520699e-25, 5.2728785e-27, -2.0522128e-28, -2.5151423e-29),
    32: (0.0, -1.6530846e-05, -1.1980404e-07, 9.5208632e-09, 1.8365831e-10, 1.9801103e-12, 3.7272929e-15, -1.8489128e-15, -1.2011312e-16, -5.1845529e-18, -1.5884655e-19, -2.4721467e-21, 9.1781182e-23, 1.029504e-23, 5.4521815e-25, 1.749561e-26, -8.4255795e-29, -4.7008883e-29),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11061207B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
