"""US8498061B2/example-2: miniature camera lens, 5 elements, 5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (9.101, 0.67, (1.5447, 56.2)),
    (-4.063, 0.34, None),
    (5.307, 0.4, (1.632, 23.4)),
    (2.253, 0.5, None),  # 5
    (5.575, 0.61, (1.5447, 56.2)),
    (INF, 0.72, None),
    (-2.71, 1.12, (1.5447, 56.2)),
    (-1.338, 0.05, None),
    (3.628, 0.99, (1.583, 30)),  # 10
    (1.321, 0.83, None),
    (INF, 0.48, (1.5163, 64.1)),
    (INF, 0.801123, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-30.0, -2.1046e-02, -5.9261e-03, -2.5609e-03, -3.1303e-03, 2.8389e-03, -9.3068e-04),
    3: (7.6859, 1.6319e-03, -5.8503e-03, 4.1599e-03, -1.4967e-03, -9.8328e-04, 1.1189e-03),
    4: (2.9008, -4.0187e-02, 2.2047e-02, -9.4282e-03, -1.0801e-03, 2.143e-03, -4.5436e-04),
    5: (-6.1508, -7.5627e-03, 1.251e-02, -6.7476e-03, 2.4239e-04, 6.6842e-04, -1.3584e-04),
    6: (-30.0, -1.4877e-02, -2.732e-04, -3.3863e-04, 1.0124e-03, -1.3701e-04, -5.9364e-06),
    7: (30.0, -2.2175e-02, 2.9966e-03, -5.2952e-04, -3.5092e-05, 2.6557e-04, -4.4412e-05),
    8: (-0.35482, 1.6556e-02, -2.1707e-03, 1.2279e-03, 1.1271e-04, -5.8785e-05, 3.7705e-06),
    9: (-3.0815, -3.507e-02, 8.5999e-03, -1.1712e-03, 1.3724e-04, 6.5754e-06, -1.3827e-06),
    10: (-6.5419, -2.454e-02, 2.4743e-03, -1.4964e-04, -3.9197e-05, 7.8227e-06, -3.4789e-07),
    11: (-4.7059, -1.7153e-02, 2.3176e-03, -3.2126e-04, 2.7414e-05, -1.3129e-06, 2.7412e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498061B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
