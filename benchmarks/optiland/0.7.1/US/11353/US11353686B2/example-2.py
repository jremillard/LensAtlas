"""US11353686B2/example-2: miniature camera lens, 7 elements, 4.283 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.283 / 1.59
HALF_FIELD = 39.9075

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.0977, 0.4848, (1.546, 56.114)),  # 1
    (3.2123, 0.1235, None),
    (2.8957, 0.6231, (1.546, 56.114)),
    (-16.0261, 0.02, None),
    (4.6472, 0.2, (1.679, 19.236)),  # 5: stop
    (2.3076, 0.6031, None),
    (-1200.0, 0.2984, (1.679, 19.236)),
    (-1200.0, 0.2107, None),
    (3.3656, 0.3072, (1.546, 56.114)),
    (3.2933, 0.2365, None),  # 10
    (3.2587, 0.3776, (1.679, 19.236)),
    (2.6817, 0.1409, None),
    (1.5589, 0.5411, (1.537, 53.955)),
    (1.3718, 0.243, None),
    (INF, 0.11, (1.519, 64.166)),  # 15
    (INF, 0.6699, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-7.583, 7.07e-02, -8.15e-02, 5.42e-02, -4.79e-02, 2.09e-02, -1.1e-03, -1.3e-03, 2e-04, 0.0),
    2: (-20.327, -5.2e-03, -1.116e-01, 6.03e-02, 2.21e-02, -3.13e-02, 9.8e-03, -2e-04, -3e-04, 0.0),
    3: (-0.2671, -3.65e-02, -3.11e-02, -1.59e-02, 8e-02, -1.64e-02, -4e-02, 2.65e-02, -5.1e-03, 0.0),
    4: (0.0, 2.21e-02, -9.6e-02, 7.22e-02, 9.09e-02, -2.138e-01, 1.659e-01, -5.96e-02, 8.3e-03, 0.0),
    5: (-4.5253, -6.97e-02, 4.32e-02, -1.46e-01, 4.306e-01, -6.073e-01, 4.481e-01, -1.664e-01, 2.47e-02, 0.0),
    6: (0.5431, -9.8e-02, 1.133e-01, -1.737e-01, 2.753e-01, -3.038e-01, 2.109e-01, -8.18e-02, 1.49e-02, 0.0),
    7: (0.0, -1.94e-02, -7.42e-02, 1.045e-01, -1.099e-01, 1.045e-01, -8.88e-02, 4.59e-02, -9.8e-03, 0.0),
    8: (0.0, -1.29e-02, -9.75e-02, 4.64e-02, 4.72e-02, -7.02e-02, 3.3e-02, -5.4e-03, 0.0, 0.0),
    9: (-43.017, 1.335e-01, -1.604e-01, 7.03e-02, -2.77e-02, 1.68e-02, -1e-02, 3e-03, -3e-04, 0.0),
    10: (-5.2037, -2.85e-02, 6.84e-02, -1.295e-01, 1.018e-01, -4.63e-02, 1.25e-02, -1.8e-03, 1e-04, 0.0),
    11: (-1.699, 2.74e-02, -1.873e-01, 1.887e-01, -1.26e-01, 5.12e-02, -1.18e-02, 1.4e-03, -7e-05, 0.0),
    12: (-0.0013, -7.88e-02, -3.14e-02, 3.55e-02, -2.06e-02, 7.2e-03, -1.4e-03, 1e-04, -6e-06, 0.0),
    13: (-0.8015, -4.138e-01, 1.98e-01, -6.35e-02, 1.57e-02, -3e-03, 4e-04, -4e-05, 2e-06, -5e-08),
    14: (-1.2781, -3e-01, 1.664e-01, -6.96e-02, 2.1e-02, -4.4e-03, 6e-04, -5e-05, 3e-06, -5e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11353686B2/example-2")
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
