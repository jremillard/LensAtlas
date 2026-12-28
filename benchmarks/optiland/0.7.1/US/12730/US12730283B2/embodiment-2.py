"""US12730283B2/embodiment-2: miniature camera lens, 7 elements, 8.419 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.419 / 1.75
HALF_FIELD = 42.275

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (3.543, 1.34, (1.4959, 81.65)),
    (13.188, 0.33, None),
    (9.942, 0.34, (1.67, 19.39)),
    (7.901, 0.752, None),  # 5
    (-30.187, 0.346, (1.67, 19.39)),
    (121.348, 0.034, None),
    (42.527, 0.863, (1.5444, 55.82)),
    (-29.173, 0.868, None),
    (10.238, 0.894, (1.5661, 37.71)),  # 10
    (8.092, 0.33, None),
    (5.184, 0.59, (1.5444, 55.82)),
    (-43.902, 1.14, None),
    (9.696, 0.538, (1.5346, 55.69)),
    (2.386, 0.35, None),  # 15
    (INF, 0.31, (1.5168, 64.17)),
    (INF, 1.11, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.025879, -1.9539e-04, 1.8338e-05, 5.2471e-05, -6.8479e-05, 3.3595e-05, -8.7141e-06, 1.1536e-06, -6.2063e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (4.8509, -2.7496e-03, -2.4646e-04, 6.4815e-04, -5.4641e-04, 2.808e-04, -8.9568e-05, 1.7205e-05, -1.8016e-06, 7.7589e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.2797, -5.7211e-03, 1.3238e-03, -6.2009e-04, 7.3505e-04, -4.4277e-04, 1.6009e-04, -3.4323e-05, 4.0997e-06, -2.1142e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.6673, -3.7336e-03, 1.309e-03, -9.7701e-04, 1.0967e-03, -6.7899e-04, 2.5507e-04, -5.7021e-05, 7.0208e-06, -3.5903e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-30.156, -4.7888e-03, -8.416e-03, 4.7556e-03, -2.398e-03, 8.0286e-04, -1.7001e-04, 2.0601e-05, -1.0242e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (2387.2, 4.2421e-03, -1.5781e-02, 7.6131e-03, -2.1439e-03, 2.692e-04, 2.7091e-05, -1.5699e-05, 2.3507e-06, -1.2855e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (131.7, 6.5091e-04, -8.6751e-03, 3.8316e-03, -3.5928e-04, -2.6159e-04, 1.139e-04, -2.1284e-05, 2.0125e-06, -7.754e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.4673, -1.4698e-02, 2.5493e-03, -3.175e-04, -2.7395e-04, 1.9297e-04, -5.7567e-05, 9.3496e-06, -8.1978e-07, 3.0787e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-7.413, -1.6247e-02, 1.698e-03, 7.6232e-04, -4.7508e-04, 1.2479e-05, 7.0076e-05, -3.2966e-05, 8.0416e-06, -1.1825e-06, 1.0001e-07, -3.2029e-09, -2.0015e-10, 2.216e-11, -6.0727e-13),
    11: (-1.0563, -1.3472e-02, -1.4641e-02, 1.0874e-02, -4.2134e-03, 1.0893e-03, -2.0199e-04, 2.7412e-05, -2.7066e-06, 1.8999e-07, -9.0697e-09, 2.6916e-10, -3.8762e-12, -5.9501e-15, 6.5662e-16),
    12: (-1.0615, 3.2744e-02, -2.3863e-02, 8.5663e-03, -2.3926e-03, 5.5313e-04, -1.0483e-04, 1.5556e-05, -1.747e-06, 1.4537e-07, -8.7751e-09, 3.7219e-10, -1.0489e-11, 1.7604e-13, -1.3295e-15),
    13: (71.927, 4.7875e-02, -1.1731e-02, -9.8577e-04, 1.3713e-03, -4.3698e-04, 8.2596e-05, -1.0624e-05, 9.7373e-07, -6.4426e-08, 3.0566e-09, -1.0138e-10, 2.2311e-12, -2.9257e-14, 1.73e-16),
    14: (-0.14707, -4.6858e-02, 5.7748e-03, -2.0756e-04, -9.2589e-05, 2.5412e-05, -3.3827e-06, 2.8135e-07, -1.5786e-08, 6.1635e-10, -1.685e-11, 3.1736e-13, -3.9323e-15, 2.8909e-17, -9.5679e-20),
    15: (-0.99967, -6.3258e-02, 1.4058e-02, -2.6639e-03, 3.9681e-04, -4.4847e-05, 3.7886e-06, -2.375e-07, 1.0984e-08, -3.7155e-10, 9.0477e-12, -1.5405e-13, 1.7378e-15, -1.1656e-17, 3.516e-20),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730283B2/embodiment-2")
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
