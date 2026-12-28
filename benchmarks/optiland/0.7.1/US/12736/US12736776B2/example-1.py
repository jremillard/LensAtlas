"""US12736776B2/example-1: wide-angle lens, 8 elements, 4.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.52 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.13, 0.609, (1.553, 71.7)),  # 1: stop
    (7.086, 0.12, None),
    (12.577, 0.22, (1.68, 18.2)),
    (5.822, 0.1, None),
    (5.527, 0.319, (1.535, 55.7)),  # 5
    (20.377, 0.337, None),
    (-290.876, 0.235, (1.68, 18.2)),
    (333.647, 0.172, None),
    (-5.614, 0.266, (1.535, 55.7)),
    (-6.107, 0.157, None),  # 10
    (3.839, 0.233, (1.614, 25.9)),
    (2.896, 0.242, None),
    (6.584, 0.47, (1.544, 56)),
    (-3.044, 0.578, None),
    (17.919, 0.38, (1.535, 55.7)),  # 15
    (1.489, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.938, 2.312e-02, 3.241e-02, -1.979e-01, 5.647e-01, -9.783e-01, 9.295e-01, -1.813e-01, -7.167e-01, 1.037e+00, -7.47e-01, 3.273e-01, -8.82e-02, 1.349e-02, -8.99e-04),
    2: (-59.628, -3.696e-02, 3.812e-01, -2.758e+00, 1.196e+01, -3.409e+01, 6.692e+01, -9.296e+01, 9.268e+01, -6.65e+01, 3.402e+01, -1.21e+01, 2.839e+00, -3.953e-01, 2.472e-02),
    3: (27.579, -1.676e-02, -3.931e-03, 4.464e-02, 2.963e-01, -2.304e+00, 7.819e+00, -1.755e+01, 2.888e+01, -3.534e+01, 3.131e+01, -1.926e+01, 7.723e+00, -1.808e+00, 1.868e-01),
    4: (11.874, 2.926e-02, -9.044e-01, 1.011e+01, -7.247e+01, 3.553e+02, -1.227e+03, 3.035e+03, -5.421e+03, 6.989e+03, -6.43e+03, 4.112e+03, -1.735e+03, 4.337e+02, -4.864e+01),
    5: (3.652, -9.997e-02, 1.822e+00, -2.242e+01, 1.745e+02, -9.128e+02, 3.338e+03, -8.73e+03, 1.65e+04, -2.255e+04, 2.205e+04, -1.501e+04, 6.757e+03, -1.806e+03, 2.169e+02),
    6: (99.0, -6.646e-02, 8.845e-01, -9.357e+00, 6.422e+01, -3.005e+02, 9.895e+02, -2.339e+03, 4.013e+03, -5.001e+03, 4.478e+03, -2.807e+03, 1.168e+03, -2.902e+02, 3.251e+01),
    7: (-99.0, -6.995e-02, -7.793e-02, 2.582e-01, -7.053e-01, -1.212e+00, 1.753e+01, -6.929e+01, 1.578e+02, -2.336e+02, 2.324e+02, -1.547e+02, 6.622e+01, -1.648e+01, 1.814e+00),
    8: (-99.0, -3.075e-02, -1.9e-01, 1.168e+00, -6.74e+00, 2.609e+01, -6.857e+01, 1.262e+02, -1.659e+02, 1.567e+02, -1.056e+02, 4.965e+01, -1.546e+01, 2.871e+00, -2.405e-01),
    9: (5.79, 6.299e-02, 1.857e-02, -9.672e-01, 3.432e+00, -6.98e+00, 9.715e+00, -9.78e+00, 7.399e+00, -4.387e+00, 2.09e+00, -7.785e-01, 2.071e-01, -3.374e-02, 2.467e-03),
    10: (5.479, 3.891e-02, 1.167e-01, -1.344e+00, 4.157e+00, -7.726e+00, 9.703e+00, -8.441e+00, 5.094e+00, -2.105e+00, 5.731e-01, -9.378e-02, 6.83e-03, 2.113e-04, -4.871e-05),
    11: (-9.239, -9.045e-02, 8.254e-02, -2.513e-01, 5.016e-01, -5.032e-01, -3.877e-02, 7.425e-01, -9.686e-01, 6.825e-01, -3.032e-01, 8.751e-02, -1.597e-02, 1.679e-03, -7.754e-05),
    12: (-1.981, -1.412e-01, 3.577e-02, -7.491e-02, 3.981e-01, -8.279e-01, 9.454e-01, -6.789e-01, 3.263e-01, -1.08e-01, 2.478e-02, -3.877e-03, 3.955e-04, -2.373e-05, 6.361e-07),
    13: (5.29, 5.189e-02, -1.431e-01, 6.152e-02, 1.525e-01, -3.035e-01, 2.764e-01, -1.563e-01, 5.96e-02, -1.577e-02, 2.908e-03, -3.67e-04, 3.025e-05, -1.468e-06, 3.179e-08),
    14: (-11.901, 7.43e-02, -4.38e-02, -4.218e-02, 1.318e-01, -1.508e-01, 1.033e-01, -4.717e-02, 1.496e-02, -3.336e-03, 5.213e-04, -5.579e-05, 3.892e-06, -1.593e-07, 2.897e-09),
    15: (2.81, -2.295e-01, 1.348e-01, -5.658e-02, 1.495e-02, -1.011e-03, -7.344e-04, 2.922e-04, -5.659e-05, 6.89e-06, -5.598e-07, 3.047e-08, -1.071e-09, 2.203e-11, -2.017e-13),
    16: (-6.783, -1.147e-01, 6.8e-02, -2.722e-02, 6.452e-03, -4.862e-04, -2.177e-04, 8.827e-05, -1.682e-05, 2.008e-06, -1.595e-07, 8.436e-09, -2.862e-10, 5.638e-12, -4.905e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736776B2/example-1")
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
