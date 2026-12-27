"""USRE46711E/embodiment-3: miniature camera lens, 7 elements, 5.2 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.2 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.247, None),  # 1: stop
    (2.76709, 0.539, (1.544, 55.9)),
    (12.6652, 0.099, None),
    (5.0448, 0.27, (1.634, 23.8)),
    (3.2593, 0.368, None),  # 5
    (10.9203, 0.462, (1.544, 55.9)),
    (6.8022, 0.085, None),
    (3.9894, 0.419, (1.544, 55.9)),
    (96.0889, 0.646, None),
    (-2.06473, 0.35, (1.634, 23.8)),  # 10
    (-3.5773, 0.07, None),
    (10.8864, 1.152, (1.535, 56.3)),
    (-1.70391, 0.097, None),
    (15.3846, 0.923, (1.535, 56.3)),
    (1.33671, 0.9, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.352553, -1.85103e-03, -3.40118e-03, 7.83761e-03, -1.1178e-02, 7.494e-03, -2.25623e-03),
    3: (-33.7368, -4.12408e-02, 4.54419e-02, -2.38616e-02, -2.36325e-03, 7.59632e-03, -3.29843e-03),
    4: (-9.47575, -8.08093e-02, 6.96078e-02, -3.13092e-02, 5.29695e-04, 5.01418e-03, -2.22181e-03),
    5: (-6.02858, -4.19419e-02, 3.07246e-02, -1.31529e-02, 2.75455e-03, -1.11157e-03, 2.12214e-04),
    6: (3.0, -9.49326e-03, -1.02428e-02, 1.38652e-03, -1.05695e-03, 0.0, 0.0),
    7: (-0.6242, -4.44571e-02, 3.51367e-03, -3.87828e-03, -3.5995e-04, 0.0, 0.0),
    8: (-16.0325, -2.44682e-02, -1.31705e-02, 3.00348e-03, -6.35328e-04, -4.41456e-04, 1.91129e-04),
    9: (-20.0, -1.02379e-02, -2.07363e-02, 3.71865e-03, 2.26563e-04, -4.60637e-05, 5.60135e-05),
    10: (-1.50067, 8.48765e-02, -8.98396e-02, 4.18718e-02, -1.47834e-02, 3.82222e-03, -4.33119e-04),
    11: (-8.18413, 2.22208e-02, -3.01459e-02, 1.25384e-02, -3.88355e-03, 8.20642e-04, -6.93937e-05),
    12: (-15.5961, -3.68193e-02, 1.6394e-02, -4.13324e-03, 3.21097e-04, 1.44523e-05, -2.2388e-06),
    13: (-5.41368, -2.752e-02, 1.17221e-03, 4.36791e-03, -1.3405e-03, 1.57879e-04, -7.06951e-06),
    14: (-1.0, -5.52252e-02, 8.08138e-03, -2.17936e-04, -2.60573e-05, -8.43969e-07, 1.80932e-07),
    15: (-4.9951, -2.04338e-02, 3.00855e-03, -3.06074e-04, 1.95617e-05, -7.52512e-07, 1.29525e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46711E/embodiment-3")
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
