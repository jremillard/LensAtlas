"""US11300763B2/example-4: telephoto lens, 20 elements, 489.84 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18  # not given in the patent
EPD = 489.84 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (219.655, 10.73, (1.618, 63.4)),  # 1
    (-3012.869, 163.5, None),
    (59.914, 10.02, (1.43387, 95.1)),
    (4865.272, 0.2, None),
    (589.841, 1.8, (1.85478, 24.8)),  # 5
    (47.637, 0.2, None),
    (47.187, 8.26, (1.43387, 95.1)),
    (298.427, 21.03, None),
    (46.798, 5.01, (1.89286, 20.4)),
    (165.35, 0.3, None),  # 10
    (115.172, 1.5, (1.8042, 46.5)),
    (30.444, 6.97, (1.43875, 94.7)),
    (136.906, 2.0, None),
    (806.974, 1.2, (1.83481, 42.7)),
    (57.417, 15.24, None),  # 15
    (150.735, 3.0, (1.43875, 94.7)),
    (-116.306, 2.0, None),
    (INF, 4.8, None),  # 18: stop
    (111.695, 3.63, (1.8, 29.8)),
    (-77.218, 1.3, (1.6968, 55.5)),  # 20
    (46.019, 2.84, None),
    (-83.07, 1.2, (1.72916, 54.7)),
    (124.163, 5.23, None),
    (36.314, 4.53, (1.54814, 45.8)),
    (604.977, 2.18, None),  # 25
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 16.44, None),
    (132.934, 4.41, (1.6134, 44.3)),
    (-64.251, 1.2, (1.59522, 67.7)),
    (28.401, 0.2, None),  # 30
    (28.442, 12.13, (1.66565, 35.6)),
    (-31.162, 1.2, (1.94595, 18)),
    (-156.312, 2.51, None),
    (-45.608, 1.4, (1.43875, 94.7)),
    (98.837, 4.97, (1.66565, 35.6)),  # 35
    (-71.558, 2.68, None),
    (-32.0, 1.6, (1.497, 81.6)),
    (-61.495, 55.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.027e-09, -1.86355e-13, 2.89947e-18, -7.42167e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-4")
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
