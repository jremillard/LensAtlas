"""US11733482B2/embodiment-5: miniature camera lens, 6 elements, 4.26 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 1.85
HALF_FIELD = 41.035

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1: stop
    (2.209, 0.659, (1.5444, 55.82)),
    (-115.191, 0.06, None),
    (5.117, 0.27, (1.68, 18.4)),
    (2.657, 0.52, None),  # 5
    (92.585, 0.35, (1.5444, 55.82)),
    (13.029, 0.146, None),
    (3.464, 0.3, (1.68, 18.4)),
    (3.022, 0.244, None),
    (569.057, 1.226, (1.5444, 55.82)),  # 10
    (-1.264, 0.476, None),
    (-12.415, 0.45, (1.5438, 56.03)),
    (1.451, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.41542, 3.5335e-03, -1.4834e-03, -3.6259e-04, -9.5564e-04, -5.2525e-04, 0.0, 0.0, 0.0, 0.0),
    3: (36.346, 2.871e-02, -3.5416e-02, 1.9659e-02, -8.2542e-03, 1.2574e-03, 0.0, 0.0, 0.0, 0.0),
    4: (5.7121, 1.0943e-02, -2.7724e-02, 3.6126e-02, -2.2011e-02, 8.0304e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-2.3839, -2.4421e-03, 3.9253e-02, -1.0528e-01, 1.8219e-01, -1.525e-01, 5.1859e-02, 0.0, 0.0, 0.0),
    6: (85.0, -7.132e-02, 2.3552e-01, -1.0391e+00, 2.4523e+00, -3.6343e+00, 3.2565e+00, -1.6264e+00, 3.4719e-01, 0.0),
    7: (65.716, -2.1269e-01, 4.4404e-01, -8.9703e-01, 1.0497e+00, -6.7649e-01, 7.3084e-02, 2.0729e-01, -1.3582e-01, 2.7913e-02),
    8: (-27.642, -2.8958e-01, 4.9263e-01, -8.7267e-01, 1.0813e+00, -9.3735e-01, 5.3058e-01, -1.8188e-01, 3.4374e-02, -2.8071e-03),
    9: (-18.914, -2.0752e-01, 2.8625e-01, -3.99e-01, 4.0215e-01, -2.8741e-01, 1.3891e-01, -4.25e-02, 7.4003e-03, -5.5808e-04),
    10: (90.0, -7.0062e-02, 6.4941e-02, -6.887e-02, 5.6452e-02, -3.1974e-02, 1.1864e-02, -2.7017e-03, 3.4036e-04, -1.8159e-05),
    11: (-2.3363, 1.0474e-02, -5.3999e-02, 5.6746e-02, -3.8951e-02, 1.7883e-02, -4.9846e-03, 8.0404e-04, -6.9227e-05, 2.4668e-06),
    12: (-11.256, -5.9421e-02, 1.124e-02, -1.2159e-04, -1.8649e-04, 2.489e-05, -1.3488e-06, 2.6853e-08, 0.0, 0.0),
    13: (-6.5449, -3.8934e-02, 9.5334e-03, -1.6953e-03, 1.6767e-04, -8.7558e-06, 1.676e-07, 1.6463e-09, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11733482B2/embodiment-5")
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
