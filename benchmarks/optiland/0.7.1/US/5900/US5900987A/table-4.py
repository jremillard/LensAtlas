"""US5900987A/table-4: projection lens, 10 elements, 41.138 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 41.138 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4998e-06, -3.5353e-09, 3.7569e-12, -1.0504e-15, -3.0877e-18, 2.432e-21),
    2: (0.0, -2.3321e-06, -4.6694e-09, -1.0033e-11, 1.7968e-14, -3.6978e-17, 1.7499e-20),
    9: (0.0, 9.4305e-07, -1.4481e-09, -1.3315e-12, 1.7778e-15, -1.2101e-18, -5.2403e-21),
    10: (0.0, 1.3499e-06, -1.7169e-09, -6.5111e-13, 5.5571e-16, 1.7201e-18, -8.3075e-21),
    18: (0.0, 1.2783e-07, 1.0188e-10, 6.5284e-14, -2.7744e-16, -3.2526e-19, -1.5926e-22),
    19: (0.0, 1.9315e-06, 3.8346e-10, 2.332e-13, -1.0526e-16, -6.0027e-19, -1.6353e-22),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.1192, 4.0, (1.491756, 57.44)),  # 1
    (28.6752, 21.75889, None),
    (256.8968, 3.0, (1.7725, 49.624284)),
    (47.0695, 8.52922, None),
    (48.37, 16.6, (1.60342, 38.03)),  # 5
    (-32.643, 3.0, (1.7725, 49.624284)),
    (INF, 19.07, None),
    (INF, 28.0, None),  # 8: stop
    (96.1698, 5.8, (1.590481, 30.87)),
    (117.8798, 1.4, None),  # 10
    (130.201, 6.5, (1.567324, 42.843119)),
    (-476.3686, 36.86854, None),
    (-128.7857, 4.0, (1.805184, 25.465194)),
    (179.5482, 8.0, (1.487489, 70.441164)),
    (-168.9204, 0.5, None),  # 15
    (69.83, 16.5, (1.487489, 70.441164)),
    (-62.5511, 0.5, None),
    (-87.8192, 7.0, (1.491756, 57.44)),
    (-103.0259, 33.25, None),
    (INF, 102.5, (1.516798, 64.198258)),  # 20
    (INF, 1.0, None),
    (INF, 3.0, (1.508471, 61.266087)),
    (INF, 9.973, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5900987A/table-4")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
