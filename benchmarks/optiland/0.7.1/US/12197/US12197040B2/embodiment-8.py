"""US12197040B2/embodiment-8: miniature camera lens, 8 elements, 6.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.8 / 1.8
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.799, None),  # 1: stop
    (2.6204, 1.095, (1.545, 56.1)),
    (15.2674, 0.167, None),
    (13.061, 0.335, (1.7, 17)),
    (5.5395, 0.322, None),  # 5
    (INF, 0.174, None),
    (189.7075, 0.378, (1.66, 20.4)),
    (-94.8479, 0.175, None),
    (-19.6633, 0.655, (1.544, 56)),
    (-13.1161, 0.606, None),  # 10
    (7.6704, 0.463, (1.566, 37.4)),
    (24.1602, 0.606, None),
    (-5.6097, 0.37, (1.566, 37.4)),
    (-4.2139, 0.174, None),
    (8.8197, 0.491, (1.544, 56)),  # 15
    (2.1512, 0.161, None),
    (2.8292, 0.805, (1.544, 56)),
    (2.925, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.367, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.769826, 5.78428e-03, 8.39328e-04, -1.65747e-04, 1.74522e-04, -7.688e-05, 1.90421e-05, -2.21399e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-62.3873, -6.68837e-03, 4.79566e-03, -1.66609e-03, 3.41445e-04, -4.84816e-05, 3.73786e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (21.4205, -1.82011e-02, 1.19994e-02, -3.74322e-03, 5.48602e-04, 9.37324e-05, -4.34954e-05, 5.9508e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.68, -1.16058e-02, 7.023e-03, 1.11837e-03, -3.69655e-03, 2.48974e-03, -7.72298e-04, 1.01784e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (99.0, -1.71556e-02, -4.28787e-03, 6.62731e-05, 1.90646e-04, -5.74472e-04, 3.86572e-04, -6.32099e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-1.0, -1.21675e-02, -5.64321e-03, 4.69636e-04, -1.73889e-04, -2.48432e-04, 3.55669e-04, -8.22233e-05, 4.53418e-06, 0.0, 0.0, 0.0, 0.0),
    9: (99.0, -9.76103e-03, 5.41803e-03, -1.70058e-02, 2.13431e-02, -1.73961e-02, 8.78029e-03, -2.5726e-03, 4.04825e-04, -2.65735e-05, 0.0, 0.0, 0.0),
    10: (32.8634, -2.15045e-02, 1.98459e-02, -3.14978e-02, 2.88197e-02, -1.62145e-02, 5.65024e-03, -1.18339e-03, 1.35837e-04, -6.50949e-06, 0.0, 0.0, 0.0),
    11: (-3.52455, -4.71293e-04, -5.52776e-03, -1.71407e-03, 1.77101e-03, -8.68301e-04, 2.52552e-04, -4.55509e-05, 4.62783e-06, -1.94189e-07, 0.0, 0.0, 0.0),
    12: (-1.0, 1.95033e-02, -1.54964e-02, 4.65441e-03, -1.96505e-03, 8.22179e-04, -2.49092e-04, 4.84212e-05, -5.57706e-06, 3.44281e-07, -8.76989e-09, 0.0, 0.0),
    13: (-99.0, 2.22462e-02, -1.433e-02, -1.45952e-03, 1.99893e-03, -5.45223e-04, 7.96984e-05, -7.33634e-06, 4.54008e-07, -1.80479e-08, 3.43445e-10, 0.0, 0.0),
    14: (-71.9803, 1.49603e-02, -7.91367e-03, -2.57702e-03, 2.06747e-03, -5.23482e-04, 6.93016e-05, -5.14684e-06, 2.03814e-07, -3.41258e-09, 3.28655e-12, 0.0, 0.0),
    15: (-50.4493, -4.70851e-02, 2.24411e-02, -8.75002e-03, 2.1211e-03, -3.23997e-04, 3.24381e-05, -2.16046e-06, 9.46722e-08, -2.61767e-09, 4.14298e-11, -2.87945e-13, 0.0),
    16: (-18.0132, -3.05266e-02, 2.13296e-02, -7.83613e-03, 1.76651e-03, -2.62939e-04, 2.62607e-05, -1.75711e-06, 7.72897e-08, -2.13232e-09, 3.32265e-11, -2.21031e-13, 0.0),
    17: (-22.785, -2.73304e-02, 1.01305e-02, -1.75476e-03, 1.39773e-04, 3.4448e-06, -2.22032e-06, 2.67287e-07, -1.7695e-08, 7.17582e-10, -1.77578e-11, 2.46924e-13, -1.48219e-15),
    18: (-0.780535, -4.60448e-02, 9.81482e-03, -1.8798e-03, 2.69283e-04, -2.69271e-05, 1.8775e-06, -9.44589e-08, 3.5618e-09, -1.01374e-10, 2.06057e-12, -2.60761e-14, 1.50569e-16),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12197040B2/embodiment-8")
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
