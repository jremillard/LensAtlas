"""US10718930B2/embodiment-3: wide-angle lens, 15 elements, 14.69 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 14.69 / 1.85
HALF_FIELD = 55.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (2786.654, 2.0, (1.6968, 55.5)),  # 1
    (24.86, 16.1, None),
    (536.422, 1.7, (1.80139, 45.5)),
    (31.89, 11.16, None),
    (-314.471, 1.4, (1.72916, 54.7)),  # 5
    (28.16, 9.83, (1.72047, 34.7)),
    (-95.904, 0.2, None),
    (44.732, 7.7, (1.8, 29.8)),
    (-47.213, 1.5, (1.95906, 17.5)),
    (-113.618, 5.45, None),  # 10
    (39.168, 3.47, (1.804, 46.6)),
    (-91.545, 1.5, (1.744, 44.8)),
    (19.557, 3.55, None),
    (-224.183, 1.3, (1.744, 44.8)),
    (74.076, 0.2, None),  # 15
    (27.322, 5.29, (1.497, 81.5)),
    (-39.876, 5.12, None),
    (INF, 7.49, None),  # 18: stop
    (-29.862, 2.68, (1.497, 81.5)),
    (-16.839, 1.25, (2.001, 29.1)),  # 20
    (-62.679, 0.21, None),
    (67.542, 1.5, (1.7725, 49.6)),
    (27.002, 10.18, (1.6516, 58.5)),
    (-29.165, 0.19, None),
    (-440.134, 3.18, (1.72903, 54)),  # 25
    (-39.98, 38.33, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 4.2403e-04, -5.42967e-05, 7.18871e-06, -4.32394e-07, -1.15501e-08, 4.04309e-09, -3.02296e-10, 1.05363e-11, -1.24089e-13, -2.15414e-15, 2.01762e-17, 3.00996e-18, -8.38311e-20, 6.81271e-22),
    2: (0.0, 2.24609e-04, -2.53562e-05, 4.96748e-07, 5.45429e-08, -1.08686e-08, 1.01515e-09, -4.39941e-11, 4.9646e-13, 2.98604e-14, -1.89107e-15, 6.2543e-17, -9.20942e-19, 0.0, 0.0),
    3: (0.0, -1.52541e-04, 6.48158e-06, -2.6837e-07, 1.65938e-08, -5.16486e-09, 6.44894e-10, -3.70923e-11, 1.08263e-12, -6.58569e-15, -1.01513e-15, 4.69814e-17, -6.78022e-19, 0.0, 0.0),
    4: (0.0, -4.10527e-05, 1.30725e-05, 8.63037e-08, 3.26968e-08, -4.36813e-09, -2.31311e-10, 5.8821e-11, -3.59363e-12, 8.81223e-14, -5.59882e-16, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 8.67237e-06, 1.10121e-05, -6.83348e-06, 1.95731e-06, -3.3263e-07, 3.43408e-08, -1.89676e-09, 6.7791e-12, 6.55188e-12, -3.89667e-13, 2.47739e-15, 6.50737e-16, -2.81595e-17, 3.82954e-19),
    25: (0.0, -1.5042e-05, -5.99362e-06, -8.04858e-07, 8.73008e-08, -5.95327e-09, 2.21968e-10, -4.75558e-12, 6.43787e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10718930B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
