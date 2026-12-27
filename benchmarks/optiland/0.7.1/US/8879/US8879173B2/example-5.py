"""US8879173B2/example-5: miniature camera lens, 4 elements, 3.93 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.93 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.266, 0.34, (1.6142, 26)),  # 1
    (1.692, 0.1, None),
    (INF, 0.05, None),  # 3: stop
    (1.265, 0.45, (1.5247, 56.2)),
    (-15.176, 1.125, None),  # 5
    (-0.546, 0.35, (1.6142, 26)),
    (-1.014, 0.02, None),
    (1.057, 0.86, (1.5247, 56.2)),
    (2.393, 0.28, None),
    (INF, 0.3, (1.5163, 64.1)),  # 10
    (INF, 1.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.936e-01, 4.98e-03, 6.27e-02, -9.322e-02, 1.485e-03, 1.773e-01, -1.65e-01),
    2: (-13.55, -1.281e-01, -2.378e-01, 1.123e-01, 3.53e-01, 6.343e-02, -8.706e-01, 3.776e-01),
    4: (-3.15, 3.911e-02, -3.177e-02, -9.195e-03, 6.068e-02, 6.148e-03, 4.211e-02, 1.102e-03),
    5: (-3177.0, 6.514e-02, 3.131e-02, 1.066e-02, -1.007e-01, 8.31e-03, -1.264e-02, 2.171e-01),
    6: (-3.005, -2.496e-01, 1.038e-01, 4.788e-02, -1.152e-02, 1.523e-03, 1.346e-02, -1.747e-02),
    7: (-3.065, -8.891e-02, 2.755e-02, 2.755e-02, 8.117e-03, -2.539e-03, -2.846e-03, 2.33e-04),
    8: (-7.241, -5.166e-03, -1.886e-03, 3.678e-04, 8.219e-05, -3.132e-06, -4.627e-06, 3.669e-07),
    9: (-10.99, -1.009e-02, -9.874e-04, 5.96e-05, 1.283e-05, 2.616e-06, 6.416e-07, -2.415e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879173B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
