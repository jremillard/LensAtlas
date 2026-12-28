"""US10746965B2/embodiment-5: miniature camera lens, 6 elements, 3.49 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.49 / 2.26
HALF_FIELD = 40.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (1.26, 0.517, (1.54392, 55.9)),
    (8.409, 0.086, None),
    (-3.343, 0.2, (1.6612, 20.3)),
    (-251.63, 0.075, None),  # 5
    (1.543, 0.21, (1.615, 25.9)),
    (1.719, 0.409, None),
    (-2.821, 0.601, (1.54392, 55.9)),
    (-1.558, 0.56, None),
    (2.387, 0.33, (1.53463, 56.3)),  # 10
    (0.956, 0.19, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.07, (1.60176, 30.7)),
    (-11.972, 0.481, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    2: (0.0, 8.4746e-03, -2.033e-01, 1.5375e+00, -6.8302e+00, 1.7596e+01, -2.6738e+01, 2.2068e+01, -7.8312e+00, 0.0, 0.0),
    3: (0.0, 3.5044e-02, -4.6164e-01, 2.6396e+00, -1.022e+01, 2.2845e+01, -3.0444e+01, 2.2175e+01, -6.8895e+00, 0.0, 0.0),
    4: (0.0, 3.41e-02, 1.8977e-02, 1.8417e+00, -6.6189e+00, 1.1921e+01, -1.1131e+01, 4.6881e+00, -4.1317e-01, 0.0, 0.0),
    5: (0.0, 2.4025e-02, -1.3538e-01, 1.9433e+00, -6.6895e+00, 1.6218e+01, -2.4689e+01, 2.1898e+01, -8.3622e+00, 0.0, 0.0),
    6: (0.0, -2.2701e-02, -1.1112e-01, -2.0465e+00, 8.3744e+00, -1.7165e+01, 1.2745e+01, 2.3712e+01, -7.2325e+01, 7.5203e+01, -2.9392e+01),
    7: (0.0, 1.8745e-02, -4.6789e-01, 1.587e+00, -2.3549e+00, -8.8945e+00, 4.8039e+01, -9.9959e+01, 1.1115e+02, -6.4731e+01, 1.5459e+01),
    8: (0.0, -3.3078e-03, -1.1271e-01, 1.1595e+00, -7.3898e+00, 2.7121e+01, -6.0811e+01, 8.5242e+01, -7.3255e+01, 3.5675e+01, -7.6438e+00),
    9: (0.0, -4.7846e-02, 4.3506e-02, -2.9213e-01, 2.4791e+00, -9.7081e+00, 2.1833e+01, -2.9438e+01, 2.3507e+01, -1.0156e+01, 1.814e+00),
    10: (0.0, 2.5657e-01, -2.596e+00, 4.7993e+00, -5.1648e+00, 3.4632e+00, -1.3664e+00, 2.845e-01, -2.3766e-02, 0.0, 0.0),
    11: (-12.305, 7.1156e-02, -1.3016e-01, -7.5693e-01, 1.8017e+00, -1.8346e+00, 1.0069e+00, -2.9062e-01, 3.4566e-02, 0.0, 0.0),
    14: (0.0, 1.5563e-01, -9.4699e-02, -1.6746e-01, 3.3393e-01, -2.5174e-01, 9.7286e-02, -1.9037e-03, 1.4889e-03, 1.9654e-07, 7.9518e-08),
}  # fmt: skip

ELEMENTS = {6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10746965B2/embodiment-5")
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
