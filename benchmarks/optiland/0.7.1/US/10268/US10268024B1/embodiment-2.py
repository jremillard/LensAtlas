"""US10268024B1/embodiment-2: miniature camera lens, 7 elements, 4 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2
HALF_FIELD = 35.735

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (2.047, 0.25, (1.725, 56.1)),
    (6.531, 0.196, None),
    (8.641, 0.258, (1.645, 22.44)),
    (3.774, 0.361, None),  # 5
    (-5.119, 0.212, (1.645, 23.5)),
    (-45.416, 0.055, None),
    (5.76, 0.55, (1.544, 56.1)),
    (-38.204, 0.38, None),
    (5.479, 0.475, (1.535, 56.1)),  # 10
    (22.357, 0.291, None),
    (1.906, 0.372, (1.535, 56.1)),
    (4.363, 0.619, None),
    (-5.228, 0.28, (1.535, 56.1)),
    (2.815, 0.412, None),  # 15
    (INF, 0.21, (1.516, 64.16)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29045, 8.073e-03, 7.1686e-03, -1.6478e-02, 5.2303e-02, -7.9668e-02, 6.3449e-02, -2.1899e-02),
    3: (-1.7452, -1.4123e-02, 1.0807e-02, 8.6693e-03, -2.0118e-02, 2.0215e-02, -1.1445e-02, 1.7459e-03),
    4: (64.328, -6.1756e-02, 5.1778e-02, 4.4372e-03, -6.3623e-02, 7.742e-02, -4.8846e-02, 1.3927e-02),
    5: (-31.649, 2.112e-02, -3.4909e-02, 9.252e-02, -1.8667e-01, 2.2479e-01, -1.7534e-01, 5.9251e-02),
    6: (17.739, -1.0451e-01, -6.6128e-02, 1.4019e-01, -1.9308e-01, 1.7816e-01, -1.0955e-01, 2.9008e-02),
    7: (62.81, -1.0099e-01, 4.402e-02, 3.0358e-02, -4.4512e-02, 1.5995e-02, 1.5864e-02, -8.9187e-03),
    8: (14.831, -9.0747e-02, 1.1158e-01, -1.0517e-01, 6.4077e-02, -3.1628e-02, 1.2707e-02, -2.4319e-03),
    9: (-37.394, -1.0713e-01, 4.6943e-02, -3.3142e-02, 2.5177e-02, -1.3036e-02, 2.6713e-03, 2.5441e-04),
    10: (-5.7048, -8.5033e-02, 3.6076e-02, -3.4016e-02, 2.2784e-02, -7.534e-03, 1.6699e-03, -2.2979e-04),
    11: (50.841, -1.7751e-01, 1.1907e-01, -6.8339e-02, 2.5171e-02, -4.1301e-03, 3.993e-04, -5.384e-05),
    12: (-3.1047, -9.6856e-02, -3.0892e-02, 3.1489e-02, -1.0578e-02, -2.6384e-03, 2.1537e-03, -2.9553e-04),
    13: (2.7785, 1.7413e-02, -1.4639e-01, 1.2483e-01, -6.2773e-02, 1.8436e-02, -2.8081e-03, 1.6975e-04),
    14: (4.7792, -1.4649e-01, 3.9355e-02, 1.8808e-02, -1.3805e-02, 3.7462e-03, -4.8624e-04, 2.4744e-05),
    15: (-5.2792, -1.2821e-01, 6.2436e-02, -2.0626e-02, 4.7639e-03, -7.3669e-04, 6.6594e-05, -2.6249e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10268024B1/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
