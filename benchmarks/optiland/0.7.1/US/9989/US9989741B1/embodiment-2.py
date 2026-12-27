"""US9989741B1/embodiment-2: camera lens, 5 elements, 10.35 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.35 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.312, None),  # 1: stop
    (4.298, 1.754, (1.545, 56.1)),
    (-5.199, 0.088, None),
    (-3.385, 2.12, (1.584, 28.2)),
    (-14.089, 0.05, None),  # 5
    (INF, 0.551, (1.544, 56)),
    (-35.19, 0.05, None),
    (1.905, 0.446, (1.559, 40.4)),
    (1.697, 0.499, None),
    (INF, 1.225, None),  # 10
    (-8.552, 0.4, (1.511, 56.8)),
    (-100.0, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.47, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3632, -2.0347e-03, -1.1295e-03, 4.9797e-04, -5.0419e-04, 2.1213e-04, -4.7416e-05, 4.1558e-06),
    3: (-1.1127, 1.3759e-02, -5.2846e-03, -2.1918e-03, 5.1555e-04, 3.8051e-04, -1.5086e-04, 1.5729e-05),
    4: (-0.66242, 3.674e-02, -1.1482e-02, 1.8215e-03, -1.1377e-03, 8.0498e-04, -2.113e-04, 1.9798e-05),
    5: (29.817, 4.5319e-02, -1.2498e-01, 1.7139e-01, -1.2e-01, 4.4864e-02, -8.6065e-03, 6.8383e-04),
    6: (0.0, 5.3359e-02, -1.7223e-01, 2.3212e-01, -1.5553e-01, 5.3832e-02, -9.0688e-03, 5.8149e-04),
    7: (-90.0, -1.8278e-02, -1.9757e-02, 5.7179e-02, -4.7083e-02, 1.7145e-02, -2.6649e-03, 1.1201e-04),
    8: (-4.5765, -8.9523e-03, -4.9165e-03, 8.4901e-03, -4.2832e-03, -3.0519e-03, 2.7175e-03, -5.2312e-04),
    9: (-2.5193, -1.0248e-02, -1.7229e-03, -7.8338e-03, 1.6135e-02, -1.369e-02, 5.5617e-03, -8.4373e-04),
    11: (20.659, -5.5386e-02, 1.1601e-02, -5.0672e-03, 2.6458e-03, -1.0857e-03, 2.6167e-04, -1.4125e-05),
    12: (-90.0, -5.3e-02, 8.8368e-03, -6.2132e-04, -1.0653e-03, 5.6079e-04, -1.2439e-04, 1.1501e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989741B1/embodiment-2")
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
