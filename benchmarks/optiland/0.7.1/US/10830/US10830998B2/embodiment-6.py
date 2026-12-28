"""US10830998B2/embodiment-6: miniature camera lens, 5 elements, 3.6 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.6 / 2.24
HALF_FIELD = 39.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.011, 0.64, (1.5439, 56)),
    (-10.84, 0.122, None),
    (53.77, 0.407, (1.6613, 20.4)),
    (3.124, 0.389, None),  # 5
    (19.117, 1.29, (1.5439, 56)),
    (-1.556, 0.664, None),
    (-2.519, 0.256, (1.5346, 56.2)),
    (18.495, 0.187, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.027, (1.56437, 37.9)),
    (2.772, 0.466, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-0.4784, -4.4401e-04, 2.0605e-04, 4.0137e-04, 2.443e-03, -1.4565e-03, -8.6186e-03, -1.1663e-03, -6.894e-04, -1.4694e-04, -3.4426e-04, -2.8728e-04, -6.2343e-04, 8.1555e-05, 2.264e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.0007e-03, 6.4904e-03, 6.3966e-03, -6.1944e-03, -9.1652e-03, -4.6423e-03, 5.7012e-04, 7.2307e-04, -7.9639e-04, -3.3375e-04, -1.0027e-03, 3.7538e-05, 5.5961e-04, -2.8862e-04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 6.6483e-03, -1.0169e-02, 4.2159e-03, 2.9793e-03, 2.3254e-03, 6.3797e-04, 1.0138e-03, 1.0538e-03, -1.0736e-04, -1.3048e-04, -3.1649e-04, 1.5076e-04, -1.45e-04, -7.3482e-05, 3.5533e-04, -1.6567e-04, 1.8028e-04, -1.0412e-04),
    5: (1.0277, 4.5031e-03, 7.9906e-05, -6.2148e-04, 3.9009e-03, 3.3137e-03, 4.0676e-03, -5.7584e-05, 1.1707e-04, 5.6026e-04, 4.2668e-04, 3.1454e-04, 1.5072e-04, 5.3123e-05, -1.5073e-04, -7.4527e-06, -5.016e-05, -1.157e-04, -3.2755e-05),
    6: (0.0, -2.7621e-03, -1.1219e-03, -1.0682e-03, -9.556e-04, -5.6512e-04, -3.7399e-04, -1.2868e-04, -4.8799e-05, 1.3761e-05, 6.6692e-05, 3.6901e-05, 6.4522e-05, 1.7315e-05, 1.1023e-05, 1.3866e-05, 1.2977e-06, -2.8079e-06, -4.6005e-06),
    7: (-2.2235, -1.1685e-03, -2.9896e-03, -8.5393e-04, -2.1567e-04, 2.1443e-05, 4.5127e-05, 3.9739e-05, 1.1086e-05, -2.197e-06, 1.4185e-06, 3.8094e-07, 1.3027e-06, 9.5268e-07, -2.6847e-07, 1.0025e-07, -1.5439e-07, 2.9873e-08, 1.9949e-08),
    8: (-1.9574, 2.8608e-03, -9.0566e-03, -1.1896e-03, -2.0943e-04, -1.1036e-03, -1.8338e-04, -1.4938e-04, 1.146e-04, -1.8784e-05, -2.7971e-05, 3.8446e-06, -1.0536e-05, 6.1499e-06, -2.0067e-06, 6.1179e-07, -2.0467e-07, -1.6129e-08, -4.5414e-08),
    9: (25.329, 4.8382e-04, 9.3431e-03, -2.4243e-03, -1.7758e-03, -3.0066e-04, 5.8852e-05, 3.8191e-06, 2.722e-07, 4.8738e-06, 4.2668e-07, -5.3922e-08, -7.2172e-08, -2.7927e-08, -1.8103e-08, -5.7517e-09, 1.2939e-09, -1.8109e-11, 4.4835e-10),
    12: (-11.467, 3.9722e-02, -5.4082e-02, 9.8515e-03, 3.8126e-04, 1.0447e-03, -4.4782e-04, -1.4594e-05, -7.9738e-06, 7.7022e-07, 1.8605e-06, 2.5611e-07, 3.0121e-08, 1.5966e-08, -2.1832e-09, -4.1265e-10, -8.0661e-10, -8.4559e-11, -3.6474e-11),
}  # fmt: skip

ELEMENTS = {5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10830998B2/embodiment-6")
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
