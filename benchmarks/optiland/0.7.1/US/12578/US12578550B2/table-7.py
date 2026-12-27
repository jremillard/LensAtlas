"""US12578550B2/table-7: miniature camera lens, 10 elements, 6.819 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.819 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.1109, 0.361, (1.544, 55.99)),  # 1: stop
    (3.2073, 0.071, None),
    (3.049, 1.062, (1.544, 55.99)),
    (50.2024, 0.044, None),
    (15.1048, 0.25, (1.639, 23.49)),  # 5
    (4.5244, 0.144, None),
    (5.2946, 0.513, (1.544, 55.99)),
    (10.4367, 0.373, None),
    (-11.0119, 0.324, (1.671, 19.24)),
    (-11.1637, 0.256, None),  # 10
    (30.5047, 0.246, (1.671, 19.24)),
    (15.2875, 0.233, None),
    (111.2031, 0.514, (1.544, 55.99)),
    (22.7434, 0.21, None),
    (-7.186, 0.341, (1.615, 25.9)),  # 15
    (-8.2644, 0.123, None),
    (2.4303, 0.446, (1.544, 55.99)),
    (4.5365, 1.427, None),
    (34.3514, 0.413, (1.535, 55.74)),
    (3.1854, 0.499, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-6.196, 1.239e-02, 1.619e-03, -2.373e-02, 5.812e-02, -3.406e-02, 1.416e-02, -4.214e-03, 8.924e-04, -1.314e-04, 1.278e-05, -7.383e-07, 1.92e-08),
    2: (-12.15, 1.386e-02, -3.807e-02, 6.525e-02, -4.938e-02, 2.539e-02, -9.875e-03, 2.87e-03, -6.1e-04, 9.167e-05, -9.204e-06, 5.529e-07, -1.501e-08),
    3: (-5.817, -4.962e-04, -8.907e-03, 1.886e-02, -3.099e-03, 6.196e-04, -6.806e-05, 3.16e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (98.0, 8.494e-03, -3.884e-02, 4.676e-02, -3.622e-03, 6.095e-04, -5.876e-05, 2.494e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (22.29, 1.162e-02, -5.512e-02, 7.583e-02, -7.953e-03, 1.467e-03, -1.532e-04, 6.948e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (3.568, -3.499e-03, -2.96e-02, 4.633e-02, -4.626e-03, 5.405e-04, 6.514e-06, -5.443e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-6.546, -2.292e-03, 1.027e-03, -6.188e-03, 6.43e-03, -1.932e-03, 3.01e-04, -1.878e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-27.17, -2.462e-03, 3.504e-03, -8.108e-03, 4.261e-03, -1.058e-03, 1.118e-04, -1.543e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (10.85, 1.045e-02, -8.296e-02, 3.021e-01, -1.602e+00, 1.481e+00, -1.008e+00, 5.024e-01, -1.808e-01, 4.561e-02, -7.642e-03, 7.628e-04, -3.429e-05),
    10: (9.11, 8.445e-03, -4.684e-02, 1.427e-01, -7.19e-01, 6.708e-01, -4.52e-01, 2.189e-01, -7.533e-02, 1.793e-02, -2.806e-03, 2.594e-04, -1.073e-05),
    11: (35.19, -2.375e-02, 2.925e-02, -1.969e-01, 7.295e-01, -4.335e-01, 1.553e-01, -2.4e-02, -5.012e-03, 3.537e-03, -8.225e-04, 9.407e-05, -4.423e-06),
    12: (-60.02, -3.272e-02, -6.785e-03, -1.047e-02, 2.38e-01, -1.621e-01, 7.358e-02, -2.279e-02, 4.819e-03, -6.821e-04, 6.2e-05, -3.339e-06, 8.558e-08),
    13: (-100.0, -8.417e-02, 4.359e-02, 9.47e-03, -1.044e-01, 1.036e-01, -6.968e-02, 3.156e-02, -9.659e-03, 1.974e-03, -2.582e-04, 1.956e-05, -6.526e-07),
    14: (52.46, -1.062e-01, 7.406e-02, -7.172e-02, 1.87e-01, -1.106e-01, 4.504e-02, -1.294e-02, 2.631e-03, -3.712e-04, 3.461e-05, -1.918e-06, 4.781e-08),
    15: (3.335, 2.724e-02, -4.945e-02, 7.651e-02, 2.2e-02, -1.547e-02, 5.903e-03, -1.452e-03, 2.41e-04, -2.7e-05, 1.964e-06, -8.391e-08, 1.598e-09),
    16: (0.582, 1.255e-02, -3.892e-02, 5.663e-02, -3.034e-03, -3.335e-04, 3.246e-04, -8.704e-05, 1.345e-05, -1.315e-06, 8.065e-08, -2.844e-09, 4.414e-11),
    17: (-7.942, 6.433e-03, -2.766e-02, 2.644e-02, -3.065e-03, 8.033e-04, -1.555e-04, 2.211e-05, -2.275e-06, 1.643e-07, -7.883e-09, 2.252e-10, -2.892e-12),
    18: (-15.8, 2.795e-02, -2.581e-02, 1.281e-02, -2.378e-04, 3.599e-05, -4.262e-06, 3.966e-07, -2.86e-08, 1.541e-09, -5.78e-11, 1.331e-12, -1.402e-14),
    19: (33.68, -6.267e-02, 1.686e-02, -2.409e-03, -4.448e-05, 6.438e-06, -6.133e-07, 4.01e-08, -1.818e-09, 5.629e-11, -1.139e-12, 1.358e-14, -7.247e-17),
    20: (-8.583, -4.057e-02, 1.356e-02, -3.614e-03, 2.409e-05, -2.81e-06, 2.413e-07, -1.499e-08, 6.615e-10, -2.016e-11, 4.027e-13, -4.737e-15, 2.486e-17),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 19,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12578550B2/table-7")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 20, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[19:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
