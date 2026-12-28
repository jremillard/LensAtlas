"""US9442275B2/embodiment-3: miniature camera lens, 6 elements, 4.567 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.567 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.40716, None),  # 1: stop
    (2.27307, 0.394773, (1.565, 58)),
    (4.65508, 0.136967, None),
    (3.59593, 0.453114, (1.514, 56.8)),
    (5.6749, 0.397828, None),  # 5
    (-5.77552, 0.200007, (1.65, 21.4)),
    (-18.0473, 0.119083, None),
    (5.72257, 0.328248, (1.53, 55.8)),
    (8.57553, 0.243133, None),
    (-10.1296, 1.316284, (1.565, 58)),  # 10
    (-1.90329, 1.082655, None),
    (-3.38047, 0.485365, (1.54, 49.7)),
    (3.41628, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.231045, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.688613, -1.09361e-02, 3.49234e-03, -2.83966e-03, 1.98391e-03, 0.0, 0.0),
    3: (-19.915022, 9.83843e-03, 6.28308e-03, 3.53996e-03, 5.67911e-04, 0.0, 0.0),
    4: (-13.44476, 2.20904e-02, 5.32584e-03, 5.2828e-03, -9.47909e-04, 0.0, 0.0),
    5: (7.106845, -1.48147e-02, -9.06469e-04, -2.70656e-03, -8.02943e-05, 0.0, 0.0),
    6: (-40.457117, -2.83855e-02, 1.22031e-03, -4.70092e-03, 5.65341e-04, 0.0, 0.0),
    7: (1.183058, -4.69319e-03, 1.17297e-02, 3.56253e-03, -2.70168e-04, 0.0, 0.0),
    8: (-49.998983, -4.68223e-02, -1.2752e-02, 1.53523e-02, -3.14722e-03, 0.0, 0.0),
    9: (-49.998565, -3.67367e-02, -2.41578e-02, 3.23851e-04, 3.45202e-03, 0.0, 0.0),
    10: (-9.182223, -1.57972e-02, -4.89652e-03, -1.19851e-02, -7.66093e-04, 4.39237e-03, -8.88106e-04),
    11: (-2.455477, -1.9363e-02, -1.75618e-03, -4.9876e-04, 5.81798e-05, 2.77543e-05, 8.31965e-07),
    12: (-8.067073, -5.69836e-02, 4.56807e-03, 5.69979e-04, -5.99545e-05, -1.99383e-05, 1.16609e-06),
    13: (-15.880321, -1.71781e-02, 1.15717e-03, -5.45157e-05, -2.63177e-06, 7.42974e-08, -2.69447e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442275B2/embodiment-3")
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
