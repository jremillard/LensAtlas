"""US11966014B2/example-5: miniature camera lens, 7 elements, 4.1 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.1 / 1.64
HALF_FIELD = 40.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.7986, 0.4883, (1.54, 55.9)),  # 1
    (-35.8767, 0.1088, None),
    (9.3621, 0.2328, (1.55, 56.1)),
    (7.9098, 0.1, None),
    (-100.0, 0.2211, (1.67, 20.4)),  # 5
    (-39.7862, 0.3395, None),
    (INF, 0.2685, None),  # 7: stop
    (-16.7623, 0.4705, (1.55, 56.1)),
    (-9.3607, 0.1149, None),
    (99.0, 0.836, (1.67, 20.4)),  # 10
    (4.5581, 0.1776, None),
    (2.3777, 0.7726, (1.55, 56.1)),
    (-24.2483, 0.8292, None),
    (45.9234, 0.22, (1.54, 55.9)),
    (1.6999, 0.1702, None),  # 15
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-5.9484, 1.1392e-02, -1.36e-03, -5.509e-02, 1.218e-01, -1.6178e-01, 1.2985e-01, -6.119e-02, 1.5431e-02, -1.59e-03),
    2: (-80.0, -4.66e-03, 1.6213e-02, 5.33e-04, -6.357e-02, 1.0683e-01, -8.535e-02, 3.6205e-02, -7.82e-03, 6.78e-04),
    3: (18.2817, -2.576e-02, 1.7199e-01, -4.5081e-01, 9.3499e-01, -1.3999e+00, 1.3901e+00, -8.496e-01, 2.8537e-01, -3.999e-02),
    4: (5.2123, -1.2545e-01, 1.063e-01, -4.81e-02, -1.6282e-01, 3.8069e-01, -3.4111e-01, 1.4129e-01, -2.268e-02, 2.34e-04),
    5: (0.0, -9.356e-02, 8.2776e-02, 3.9158e-02, -2.9618e-01, 5.8681e-01, -6.0882e-01, 3.4607e-01, -1.0129e-01, 1.1913e-02),
    6: (37.1745, -1.568e-02, 8.198e-03, 1.6847e-01, -4.6353e-01, 7.0269e-01, -6.5959e-01, 3.7189e-01, -1.1499e-01, 1.5076e-02),
    8: (0.0, -2.654e-02, -3.8e-05, -3.685e-02, 9.6477e-02, -1.2741e-01, 9.0014e-02, -3.283e-02, 4.659e-03, 1.2e-04),
    9: (9.8505, -3.507e-02, -9.142e-02, 1.9614e-01, -3.4068e-01, 4.089e-01, -3.2211e-01, 1.5671e-01, -4.253e-02, 4.903e-03),
    10: (0.0, -3.787e-02, -6.196e-02, 1.2117e-01, -1.7187e-01, 1.4181e-01, -6.123e-02, 5.665e-03, 5.075e-03, -1.42e-03),
    11: (-27.9167, -6.583e-02, 3.8776e-02, -1.733e-02, 1.39e-04, 4.506e-03, -2.77e-03, 8.36e-04, -1.3e-04, 8.28e-06),
    12: (-1.5157, -8.504e-02, 4.4186e-02, -1.722e-02, 3.238e-03, 2.12e-04, -2.5e-04, 4.31e-05, -1.9e-06, -6.7e-08),
    13: (-80.0, 1.1473e-02, -2.715e-02, 2.6426e-02, -1.685e-02, 6.735e-03, -1.67e-03, 2.47e-04, -2e-05, 6.63e-07),
    14: (72.329, -3.5346e-01, 2.4514e-01, -1.0881e-01, 3.0447e-02, -5.15e-03, 5.04e-04, -2.5e-05, 4.03e-07, 8.08e-09),
    15: (-10.1075, -1.1317e-01, 7.2299e-02, -2.793e-02, 7.024e-03, -1.18e-03, 1.32e-04, -9.5e-06, 3.88e-07, -6.9e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11966014B2/example-5")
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
