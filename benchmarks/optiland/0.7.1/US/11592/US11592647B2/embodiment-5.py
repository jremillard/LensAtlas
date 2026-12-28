"""US11592647B2/embodiment-5: miniature camera lens, 5 elements, 3.5 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 450.0
STOP = 3
EPD = 3.5 / 1.4
HALF_FIELD = 40.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.4971, 0.4666, (1.62, 23.5)),  # 1
    (3.8105, 0.1384, None),
    (INF, 0.269, None),  # 3: stop
    (70.4148, 0.4926, (1.64, 20.4)),
    (9.9628, 0.1535, None),  # 5
    (1.528, 0.5131, (1.62, 23.5)),
    (2.45, 0.6815, None),
    (-2.3398, 0.8568, (1.64, 20.4)),
    (-1.2683, 0.03, None),
    (2.0961, 0.6291, (1.62, 23.5)),  # 10
    (1.0693, 0.7815, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.5445, 4.5178e-02, -1.632e-02, -3.326e-02, 9.0874e-02, -1.2655e-01, 1.0041e-01, -4.599e-02, 1.1181e-02, -1.1e-03),
    2: (-11.8685, 8.28e-03, -5.557e-02, 1.9102e-01, -4.5577e-01, 6.3376e-01, -5.4388e-01, 2.8293e-01, -8.18e-02, 1.012e-02),
    4: (-40.6302, -7.635e-02, 1.0963e-01, -3.0231e-01, 5.4168e-01, -6.623e-01, 5.2631e-01, -2.5937e-01, 7.2026e-02, -8.61e-03),
    5: (-99.0, -2.9219e-01, 3.576e-01, -4.9517e-01, 5.8411e-01, -5.2327e-01, 3.2637e-01, -1.3154e-01, 3.0571e-02, -3.11e-03),
    6: (-0.143, -2.4186e-01, 1.9646e-01, -3.1064e-01, 3.3219e-01, -2.3595e-01, 1.0783e-01, -3.107e-02, 5.302e-03, -4.3e-04),
    7: (-1.9905, 7.4792e-02, -1.1772e-01, 5.0245e-02, 1.1207e-02, -2.028e-02, 7.621e-03, -7.6e-04, -1.8e-04, 3.49e-05),
    8: (-1.8901, 6.7433e-02, -6.546e-02, 7.1394e-02, -7.324e-02, 6.1037e-02, -3.009e-02, 7.934e-03, -9.9e-04, 3.89e-05),
    9: (-1.0718, 1.2846e-01, -1.7891e-01, 2.2367e-01, -2.1253e-01, 1.3911e-01, -5.965e-02, 1.6134e-02, -2.49e-03, 1.65e-04),
    10: (-1.6892, -9.932e-02, 4.7122e-02, -2.838e-02, 1.4388e-02, -4.9e-03, 1.071e-03, -1.4e-04, 1.09e-05, -3.5e-07),
    11: (-4.5445, -2.923e-02, 1.1051e-02, -7.58e-03, 3.858e-03, -1.21e-03, 2.31e-04, -2.7e-05, 1.69e-06, -4.6e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11592647B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
