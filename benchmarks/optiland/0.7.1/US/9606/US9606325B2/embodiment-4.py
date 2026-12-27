"""US9606325B2/embodiment-4: miniature camera lens, 5 elements, 5.08 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.08 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.169, None),  # 1: stop
    (1.958, 0.559, (1.544, 55.9)),
    (-5.17, 0.038, None),
    (-11.737, 0.45, (1.639, 23.5)),
    (5.076, 0.398, None),  # 5
    (-2.292, 0.24, (1.544, 55.9)),
    (-2.994, 1.239, None),
    (9.719, 0.75, (1.544, 55.9)),
    (9.273, 0.179, None),
    (2.332, 0.75, (1.544, 55.9)),  # 10
    (1.616, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.24749, 1.0695e-02, 1.4756e-02, -2.555e-02, 4.708e-02, -2.5957e-02, 0.0),
    3: (11.134, 8.4988e-02, -1.5037e-01, 2.4616e-01, -1.6332e-01, 4.057e-03, 0.0),
    4: (28.553, 4.1477e-02, -1.6505e-01, 3.029e-01, -2.2624e-01, 1.7876e-02, -1.2111e-08),
    5: (-12.349, -1.75e-02, 4.6901e-02, -1.8437e-01, 4.6121e-01, -3.2769e-01, 0.0),
    6: (4.3415, 5.1978e-02, 8.8899e-03, 6.9461e-02, 2.2964e-01, -1.8473e-01, -1.5625e-08),
    7: (5.4365, 4.0285e-02, 9.1812e-03, 1.6327e-02, 1.1466e-01, -8.9106e-02, 0.0),
    8: (21.908, 3.3677e-02, -5.8411e-02, 2.084e-02, -1.5392e-03, -1.3892e-03, 0.0),
    9: (20.325, 1.3226e-02, -4.1258e-02, 3.0265e-02, -9.5886e-03, 1.0668e-03, 0.0),
    10: (-1.7738, -1.6113e-01, 2.9877e-02, 1.628e-02, -8.5271e-03, 1.1071e-03, 0.0),
    11: (-1.0121, -1.926e-01, 7.815e-02, -2.4798e-02, 5.4338e-03, -7.964e-04, 5.4438e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-4")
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
