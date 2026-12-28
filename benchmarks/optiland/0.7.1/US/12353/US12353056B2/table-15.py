"""US12353056B2/table-15: miniature camera lens, 7 elements, 4.61 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.61 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9396, 0.6782, (1.544, 56)),  # 1: stop
    (5.5483, 0.1129, None),
    (8.1798, 0.22, (1.68, 18.2)),
    (4.7791, 0.1589, None),
    (10.468, 0.373, (1.535, 55.7)),  # 5
    (-25.5247, 0.2943, None),
    (-10.3578, 0.22, (1.68, 18.2)),
    (-38.9148, 0.2998, None),
    (5.2292, 0.2276, (1.635, 24)),
    (4.598, 0.3838, None),  # 10
    (6.2519, 0.378, (1.567, 37.4)),
    (-5.5352, 0.8274, None),
    (16.6781, 0.4748, (1.535, 55.7)),
    (1.7018, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.5412, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.941, 2.396e-02, 4.923e-02, -3.292e-01, 1.287e+00, -3.305e+00, 5.807e+00, -7.214e+00, 6.455e+00, -4.19e+00, 1.96e+00, -6.459e-01, 1.425e-01, -1.893e-02, 1.145e-03),
    2: (-36.282, -2.747e-02, 2.211e-01, -1.635e+00, 7.461e+00, -2.288e+01, 4.915e+01, -7.568e+01, 8.441e+01, -6.816e+01, 3.939e+01, -1.586e+01, 4.218e+00, -6.66e-01, 4.722e-02),
    3: (17.873, -5.696e-02, 2.454e-01, -1.958e+00, 1.181e+01, -4.758e+01, 1.326e+02, -2.628e+02, 3.755e+02, -3.881e+02, 2.875e+02, -1.487e+02, 5.106e+01, -1.045e+01, 9.642e-01),
    4: (12.963, -2.256e-03, -4.74e-01, 5.901e+00, -4.579e+01, 2.462e+02, -9.369e+02, 2.554e+03, -5.022e+03, 7.115e+03, -7.184e+03, 5.038e+03, -2.33e+03, 6.389e+02, -7.862e+01),
    5: (12.127, -4.065e-02, 8.606e-01, -1.24e+01, 1.068e+02, -5.986e+02, 2.298e+03, -6.225e+03, 1.209e+04, -1.689e+04, 1.682e+04, -1.164e+04, 5.316e+03, -1.44e+03, 1.752e+02),
    6: (-94.741, -2.533e-02, 4.49e-03, 5.839e-01, -6.59e+00, 3.706e+01, -1.324e+02, 3.257e+02, -5.706e+02, 7.193e+02, -6.479e+02, 4.066e+02, -1.687e+02, 4.157e+01, -4.6e+00),
    7: (33.364, -9.645e-02, 6.894e-02, -5.338e-01, 4.034e+00, -2.273e+01, 8.641e+01, -2.278e+02, 4.257e+02, -5.676e+02, 5.356e+02, -3.491e+02, 1.493e+02, -3.771e+01, 4.257e+00),
    8: (99.0, -1.027e-01, -1.074e-02, 5.665e-01, -2.644e+00, 6.634e+00, -1.057e+01, 1.061e+01, -5.418e+00, -1.208e+00, 4.386e+00, -3.545e+00, 1.529e+00, -3.588e-01, 3.618e-02),
    9: (-31.927, -2.077e-01, 2.494e-01, -5.808e-01, 2.089e+00, -5.805e+00, 1.09e+01, -1.423e+01, 1.322e+01, -8.814e+00, 4.172e+00, -1.365e+00, 2.919e-01, -3.657e-02, 2.023e-03),
    10: (1.053, -2.515e-01, 1.801e-01, -1.83e-01, 4.466e-01, -1.105e+00, 1.812e+00, -2.017e+00, 1.584e+00, -8.908e-01, 3.564e-01, -9.872e-02, 1.793e-02, -1.915e-03, 9.098e-05),
    11: (5.34, -2.315e-03, -6.672e-02, 1.335e-01, -1.899e-01, 2.087e-01, -1.87e-01, 1.26e-01, -6.046e-02, 2.023e-02, -4.662e-03, 7.237e-04, -7.224e-05, 4.187e-06, -1.072e-07),
    12: (-6.014, 4.891e-02, 1.227e-02, -9.347e-02, 2.018e-01, -2.445e-01, 1.816e-01, -8.913e-02, 3.022e-02, -7.211e-03, 1.212e-03, -1.405e-04, 1.07e-05, -4.823e-07, 9.745e-09),
    13: (-3.76, -1.834e-01, 7.836e-02, -1.173e-02, -3.847e-03, 2.69e-03, -7.743e-04, 1.394e-04, -1.719e-05, 1.498e-06, -9.251e-08, 3.969e-09, -1.127e-10, 1.907e-12, -1.457e-14),
    14: (-5.183, -1.106e-01, 6.321e-02, -2.63e-02, 8.151e-03, -1.895e-03, 3.304e-04, -4.34e-05, 4.308e-06, -3.215e-07, 1.775e-08, -7.012e-10, 1.869e-11, -2.999e-13, 2.181e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12353056B2/table-15")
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
