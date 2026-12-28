"""US10746965B2/embodiment-6: miniature camera lens, 6 elements, 3.51 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.51 / 2.06
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.318, None),  # 1: stop
    (1.252, 0.493, (1.54392, 55.9)),
    (7.131, 0.04, None),
    (7.33, 0.226, (1.6612, 20.3)),
    (2.675, 0.424, None),  # 5
    (-3754.284, 0.206, (1.6612, 20.3)),
    (21.294, 0.25, None),
    (-4.924, 0.71, (1.54392, 55.9)),
    (-1.442, 0.509, None),
    (3.704, 0.305, (1.53463, 56.3)),  # 10
    (1.143, 0.27, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.027, (1.56437, 37.9)),
    (10.911, 0.371, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    2: (0.0, -4.7072e-02, 4.8991e-01, -2.7471e+00, 9.0551e+00, -1.5731e+01, 6.0858e+00, 2.945e+01, -6.01e+01, 4.8391e+01, -1.4964e+01),
    3: (0.0, -1.5103e-02, 1.296e-01, -9.8337e-01, 3.4606e+00, -7.0678e+00, 8.2828e+00, -4.3641e+00, 2.6828e-01, -2.7323e-01, 4.5266e-01),
    4: (0.0, 2.7884e-02, -2.6193e-01, 1.1315e+00, -2.5865e+00, 1.507e+00, 1.0386e+01, -3.3641e+01, 4.909e+01, -3.7281e+01, 1.1733e+01),
    5: (0.0, -1.0513e-03, -5.0529e-02, 1.0052e+00, -2.642e+00, -4.0673e+00, 4.7161e+01, -1.3513e+02, 1.9673e+02, -1.4896e+02, 4.696e+01),
    6: (0.0, 3.116e-02, -5.8586e-01, 2.3511e+00, -1.1369e+01, 3.8389e+01, -8.893e+01, 1.3665e+02, -1.3296e+02, 7.471e+01, -1.8535e+01),
    7: (0.0, 2.4537e-04, -1.7173e-01, -4.3723e-01, 3.0091e+00, -1.1739e+01, 2.8366e+01, -4.3179e+01, 4.0193e+01, -2.0405e+01, 4.254e+00),
    8: (0.0, -6.6975e-02, 1.2203e-01, 1.3878e+00, -1.1929e+01, 4.1118e+01, -7.9662e+01, 9.2293e+01, -6.3004e+01, 2.3321e+01, -3.6087e+00),
    9: (-0.64745, -4.9895e-02, 1.9546e-01, -5.1523e-01, 6.884e-01, 3.4254e-02, -1.0415e+00, 8.1371e-01, 1.5493e-01, -3.7636e-01, 1.066e-01),
    10: (0.0, 1.6969e-01, -1.5949e+00, 2.5187e+00, -1.9004e+00, -1.9568e-02, 1.4805e+00, -1.3747e+00, 5.8833e-01, -1.2322e-01, 1.0052e-02),
    11: (-12.89, 3.6025e-02, 3.5053e-01, -1.8631e+00, 3.4178e+00, -3.5571e+00, 2.3475e+00, -1.0037e+00, 2.7051e-01, -4.2114e-02, 2.9221e-03),
    14: (0.0, 1.1135e-01, -3.067e-01, 3.691e-01, -3.7081e-01, 3.1171e-01, -1.7825e-01, 6.0576e-02, -1.0705e-02, 6.6431e-04, 2.2541e-05),
}  # fmt: skip

ELEMENTS = {6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10746965B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
