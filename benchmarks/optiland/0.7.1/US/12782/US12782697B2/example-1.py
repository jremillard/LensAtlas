"""US12782697B2/example-1: camera lens, 29 elements, 7.48 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31
EPD = 7.48 / 1.77
HALF_FIELD = 36.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1989.919, 6.0, (1.83481, 42.7)),  # 1
    (343.385, 1.5, None),
    (340.988, 25.49, (1.43387, 95.1)),
    (-798.11, 0.2, None),
    (576.885, 14.12, (1.43387, 95.1)),  # 5
    (-1695.032, 23.99, None),
    (364.89, 17.66, (1.43387, 95.1)),
    (-4489.43, 0.25, None),
    (289.702, 17.83, (1.43387, 95.1)),
    (2932.921, 1.88, None),  # 10
    (190.504, 15.55, (1.43387, 95.1)),
    (424.796, 3.49, None),
    (-383.841, 2.2, (2.00331, 28.3)),
    (32.49, 11.84, None),
    (-44.078, 1.45, (1.79952, 42.2)),  # 15
    (47.618, 11.7, (1.89285, 20.4)),
    (-48.151, 1.79, None),
    (-37.117, 2.0, (1.83481, 42.7)),
    (-85.01, 294.93, None),
    (105.725, 8.73, (1.788, 47.4)),  # 20
    (967.961, 4.99, None),
    (137.524, 15.67, (1.43875, 94.7)),
    (-140.378, 0.76, None),
    (143.798, 2.5, (1.85478, 24.8)),
    (71.354, 8.08, None),  # 25
    (84.942, 14.69, (1.497, 81.5)),
    (-244.355, 2.6, (1.84666, 23.8)),
    (5160.507, 0.2, None),
    (286.828, 7.18, (1.59522, 67.7)),
    (-204.22, 3.0, None),  # 30
    (INF, 3.11, None),  # 31: stop
    (-1575.347, 1.4, (1.8919, 37.1)),
    (36.84, 0.95, None),
    (32.181, 3.92, (1.92286, 18.9)),
    (66.232, 6.09, None),  # 35
    (-41.236, 1.5, (1.883, 40.8)),
    (-60.213, 8.15, None),
    (-241.324, 1.5, (1.8919, 37.1)),
    (43.699, 4.19, (1.84666, 23.8)),
    (375.433, 4.79, None),  # 40
    (-54.596, 1.5, (1.883, 40.8)),
    (152.708, 7.9, (1.51742, 52.4)),
    (-27.763, 15.8, None),
    (59.604, 4.99, (1.53172, 48.8)),
    (-128.952, 1.4, None),  # 45
    (-75.323, 1.5, (1.8919, 37.1)),
    (35.799, 7.43, (1.48749, 70.2)),
    (-112.79, 0.2, None),
    (93.996, 7.38, (1.51633, 64.1)),
    (-36.203, 1.5, (1.883, 40.8)),  # 50
    (-84.026, 0.2, None),
    (65.522, 6.25, (1.54814, 45.8)),
    (-61.03, 10.0, None),
    (INF, 33.0, (1.60859, 46.4)),
    (INF, 13.2, (1.51633, 64.2)),  # 55
    (INF, 13.28, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (2.0, -4.0506e-07, 2.79674e-06, -4.83707e-08, 2.18657e-08, -5.56176e-09, 7.32202e-10, -5.49621e-11, 2.12926e-12, -7.40424e-15, -3.50563e-15, 1.86927e-16, -4.90182e-18, 6.78738e-20, -3.80788e-22),
    21: (-2.0, -1.6259e-07, 3.8151e-07, -2.84792e-09, 1.54971e-10, -1.05666e-12, -3.83744e-13, 2.55941e-14, -8.68258e-16, 2.02105e-17, -3.54544e-19, 4.69195e-21, -6.3908e-23, 1.05641e-24, -9.01375e-27),
    29: (-1.75661, -4.66698e-07, 2.81546e-08, -8.40144e-08, 1.27106e-08, -1.10345e-09, 5.47326e-11, -1.30281e-12, -3.03591e-15, 7.47107e-16, 4.91519e-18, -1.13669e-18, 3.18642e-20, -3.85878e-22, 1.79803e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782697B2/example-1")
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
