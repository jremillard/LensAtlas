"""US11300763B2/example-5: telephoto lens, 20 elements, 489.83 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 489.83 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (224.322, 10.73, (1.617, 62.8)),  # 1
    (-2298.79, 162.69, None),
    (60.451, 10.02, (1.43387, 95.1)),
    (3457.269, 0.2, None),
    (470.68, 1.8, (1.85478, 24.8)),  # 5
    (47.276, 0.43, None),
    (47.033, 8.32, (1.43387, 95.1)),
    (285.083, 18.88, None),
    (INF, 2.0, None),  # 9: stop
    (47.188, 4.96, (1.89286, 20.4)),  # 10
    (160.551, 0.3, None),
    (109.879, 1.5, (1.8042, 46.5)),
    (30.776, 6.91, (1.43875, 94.7)),
    (133.954, 2.0, None),
    (982.964, 1.2, (1.83481, 42.7)),  # 15
    (57.866, 16.29, None),
    (165.576, 2.99, (1.43875, 94.7)),
    (-110.306, 6.71, None),
    (114.097, 3.62, (1.8, 29.8)),
    (-76.911, 1.3, (1.6968, 55.5)),  # 20
    (46.536, 2.81, None),
    (-84.72, 1.2, (1.72916, 54.7)),
    (121.397, 4.81, None),
    (36.775, 4.45, (1.54814, 45.8)),
    (697.08, 2.15, None),  # 25
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 17.17, None),
    (130.003, 4.29, (1.6134, 44.3)),
    (-68.119, 1.2, (1.59522, 67.7)),
    (28.425, 0.2, None),  # 30
    (28.46, 12.04, (1.66565, 35.6)),
    (-31.688, 1.2, (1.94595, 18)),
    (-164.733, 2.36, None),
    (-45.396, 1.4, (1.43875, 94.7)),
    (99.036, 5.09, (1.66565, 35.6)),  # 35
    (-68.698, 2.5, None),
    (-32.793, 1.6, (1.497, 81.6)),
    (-65.842, 55.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.67032e-09, -1.93063e-13, 3.23293e-18, -7.35981e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
