"""US10578838B2/embodiment-9: miniature camera lens, 5 elements, 5.19 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.19 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4, 0.713, (1.545, 56.1)),  # 1
    (-118.552, 0.072, None),  # 2: stop
    (221.574, 0.2, (1.65, 21.5)),
    (2.419, 0.198, None),
    (INF, 0.25, None),  # 5
    (75.931, 0.421, (1.66, 20.4)),
    (-17.521, 0.249, None),
    (-4.255, 0.25, (1.639, 23.5)),
    (-3.525, 1.171, None),
    (194.039, 0.36, (1.544, 55.9)),  # 10
    (2.372, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.599, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.27311, -2.9171e-03, 1.9887e-01, -1.1341e+00, 4.1214e+00, -9.3186e+00, 1.3268e+01, -1.1528e+01, 5.5924e+00, -1.1614e+00),
    2: (90.0, 1.4471e-01, -7.2663e-01, 4.1985e+00, -1.9949e+01, 6.481e+01, -1.3433e+02, 1.6929e+02, -1.1807e+02, 3.4896e+01),
    3: (-99.0, 2.3247e-01, -1.3458e+00, 8.0133e+00, -3.8649e+01, 1.2774e+02, -2.7153e+02, 3.5301e+02, -2.5501e+02, 7.8281e+01),
    4: (-2.3992, 1.5648e-01, 2.8374e-01, -6.6223e+00, 4.8446e+01, -1.9528e+02, 4.7744e+02, -7.0176e+02, 5.7062e+02, -1.9719e+02),
    6: (-99.0, -2.3558e-02, -1.3527e-02, -2.0239e-01, 2.8177e+00, -1.4154e+01, 3.8219e+01, -5.6511e+01, 4.3454e+01, -1.3573e+01),
    7: (43.185, -1.7637e-01, 4.3792e-01, -2.7063e+00, 8.1051e+00, -1.3616e+01, 9.988e+00, 4.0515e+00, -1.152e+01, 5.3787e+00),
    8: (-33.87, -2.2459e-01, -7.1187e-01, 6.0399e+00, -2.9184e+01, 8.217e+01, -1.4378e+02, 1.5573e+02, -9.5532e+01, 2.5193e+01),
    9: (-0.91959, -7.0411e-02, -9.7671e-02, 8.6347e-01, -2.9281e+00, 5.3991e+00, -5.4669e+00, 3.0279e+00, -8.5154e-01, 9.2873e-02),
    10: (90.0, -3.7777e-01, 4.6748e-01, -4.3725e-01, 3.0038e-01, -1.4325e-01, 4.5756e-02, -9.2852e-03, 1.074e-03, -5.3539e-05),
    11: (-33.505, -1.8115e-01, 1.4923e-01, -8.7695e-02, 3.3003e-02, -7.0632e-03, 5.0241e-04, 1.124e-04, -2.6993e-05, 1.6971e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-9")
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
