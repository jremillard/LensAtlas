"""US11300763B2/example-6: telephoto lens, 21 elements, 584.73 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 584.73 / 4.12
HALF_FIELD = 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (285.093, 12.55, (1.59349, 67)),  # 1
    (-1479.042, 190.55, None),
    (69.072, 11.87, (1.43387, 95.1)),
    (685.012, 0.2, None),
    (228.115, 1.8, (1.85478, 24.8)),  # 5
    (53.787, 3.19, None),
    (54.922, 9.82, (1.43387, 95.1)),
    (244.661, 12.9, None),
    (56.988, 6.15, (1.89286, 20.4)),
    (143.41, 0.3, None),  # 10
    (106.556, 1.5, (1.8042, 46.5)),
    (36.998, 11.01, (1.43875, 94.7)),
    (287.228, 2.0, None),
    (INF, 1.89, None),  # 14: stop
    (2060.029, 1.2, (1.83481, 42.7)),  # 15
    (63.704, 31.52, None),
    (288.621, 3.43, (1.43875, 94.7)),
    (-91.977, 4.37, None),
    (151.454, 2.98, (2.00069, 25.5)),
    (-154.501, 1.3, (1.72916, 54.7)),  # 20
    (48.458, 3.45, None),
    (-92.062, 1.2, (1.72916, 54.7)),
    (97.879, 2.62, None),
    (74.517, 3.9, (1.71736, 29.5)),
    (-99.598, 0.45, None),  # 25
    (-80.109, 1.2, (1.92286, 20.9)),
    (-120.673, 15.0, None),
    (125.923, 6.79, (1.6134, 44.3)),
    (-32.48, 1.2, (1.59522, 67.7)),
    (49.025, 0.2, None),  # 30
    (43.296, 6.42, (1.66565, 35.6)),
    (-72.016, 1.2, (1.94595, 18)),
    (151.132, 2.0, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 27.4, None),  # 35
    (153.921, 1.4, (1.43875, 94.7)),
    (57.557, 5.17, (1.66565, 35.6)),
    (-437.624, 2.66, None),
    (-60.164, 1.6, (1.497, 81.6)),
    (-204.792, 55.69, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.76072e-09, -8.09258e-14, 9.85458e-19, -1.39258e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-6")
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
