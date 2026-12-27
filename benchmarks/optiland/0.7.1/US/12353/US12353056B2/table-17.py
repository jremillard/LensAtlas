"""US12353056B2/table-17: miniature camera lens, 7 elements, 4.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0948, 0.7386, (1.544, 56)),  # 1: stop
    (6.1218, 0.1379, None),
    (9.05, 0.22, (1.68, 18.2)),
    (5.1527, 0.1779, None),
    (10.9487, 0.4055, (1.535, 55.7)),  # 5
    (-27.5703, 0.3287, None),
    (-10.8002, 0.2249, (1.68, 18.2)),
    (-44.2184, 0.2952, None),
    (5.607, 0.2251, (1.635, 24)),
    (4.8838, 0.4209, None),  # 10
    (6.5894, 0.4859, (1.567, 37.4)),
    (-6.081, 0.9447, None),
    (20.3643, 0.4979, (1.535, 55.7)),
    (1.8491, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.5368, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.934, 2.601e-02, -3.593e-02, 2.022e-01, -7.492e-01, 1.839e+00, -3.123e+00, 3.755e+00, -3.234e+00, 1.999e+00, -8.778e-01, 2.67e-01, -5.344e-02, 6.323e-03, -3.349e-04),
    2: (-34.937, -2.772e-02, 2.064e-01, -1.145e+00, 3.93e+00, -9.12e+00, 1.494e+01, -1.772e+01, 1.538e+01, -9.773e+00, 4.488e+00, -1.448e+00, 3.11e-01, -3.987e-02, 2.306e-03),
    3: (19.567, -5.73e-02, 3.115e-01, -1.91e+00, 8.103e+00, -2.33e+01, 4.724e+01, -6.936e+01, 7.485e+01, -5.955e+01, 3.461e+01, -1.431e+01, 3.993e+00, -6.741e-01, 5.203e-02),
    4: (12.715, 1.715e-02, -6.538e-01, 6.428e+00, -4.065e+01, 1.789e+02, -5.61e+02, 1.268e+03, -2.078e+03, 2.463e+03, -2.087e+03, 1.231e+03, -4.798e+02, 1.11e+02, -1.153e+01),
    5: (4.137, -7.321e-03, 1.378e-02, -1.019e+00, 1.245e+01, -7.872e+01, 3.096e+02, -8.15e+02, 1.488e+03, -1.91e+03, 1.72e+03, -1.064e+03, 4.307e+02, -1.027e+02, 1.094e+01),
    6: (-37.607, -1.77e-02, -7.014e-03, 1.219e-01, -7.893e-01, 2.468e+00, -3.837e+00, 1.089e+00, 7.36e+00, -1.594e+01, 1.725e+01, -1.139e+01, 4.654e+00, -1.089e+00, 1.121e-01),
    7: (42.246, -5.964e-02, -2.099e-01, 1.975e+00, -1.108e+01, 4.057e+01, -1.031e+02, 1.871e+02, -2.452e+02, 2.325e+02, -1.579e+02, 7.485e+01, -2.35e+01, 4.393e+00, -3.699e-01),
    8: (99.0, -8.092e-02, -2.338e-02, 5.917e-01, -3.023e+00, 9.029e+00, -1.825e+01, 2.608e+01, 2.68e+01, 1.984e+01, -1.047e+01, 3.827e+00, -9.184e-01, 1.296e-01, -8.101e-03),
    9: (-30.875, -1.763e-01, 2.437e-01, -6.341e-01, 1.814e+00, -3.939e+00, 6.077e+00, -6.695e+00, 5.306e+00, -3.022e+00, 1.223e+00, -3.425e-01, 6.286e-02, -6.785e-03, 3.253e-04),
    10: (1.16, -2.051e-01, 1.947e-01, -3.932e-01, 8.858e-01, -1.536e+00, 1.915e+00, -1.716e+00, 1.108e+00, -5.144e-01, 1.696e-01, -3.862e-02, 5.768e-03, -5.073e-04, 1.989e-05),
    11: (5.266, -1.356e-03, -8.738e-03, -1.684e-02, 2.996e-02, -3.248e-02, 2.522e-02, -1.434e-02, 5.927e-03, -1.767e-03, 3.758e-04, -5.549e-05, 5.385e-06, -3.075e-07, 7.802e-09),
    12: (-1.887, 4.376e-02, -1.005e-04, -1.542e-02, 9.693e-03, -4.219e-03, 2.143e-03, -1.246e-03, 5.623e-04, -1.717e-04, 3.49e-05, -4.671e-06, 3.961e-07, -1.93e-08, 4.117e-10),
    13: (-4.575, -1.517e-01, 8.4e-02, -4.066e-02, 1.63e-02, -4.775e-03, 9.968e-04, -1.497e-04, 1.634e-05, -1.3e-06, 7.466e-08, -3.018e-09, 8.148e-11, -1.319e-12, 9.681e-15),
    14: (-5.852, -8.552e-02, 5.171e-02, -2.412e-02, 8.174e-03, -1.985e-03, 3.477e-04, -4.44e-05, 4.16e-06, -2.859e-07, 1.424e-08, -5.002e-10, 1.175e-11, -1.657e-13, 1.059e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12353056B2/table-17")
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
