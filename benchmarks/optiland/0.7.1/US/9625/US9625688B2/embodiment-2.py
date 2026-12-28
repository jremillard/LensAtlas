"""US9625688B2/embodiment-2: camera lens, 10 elements, 34.49 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 34.49 / 2.02
HALF_FIELD = 32.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.46, 2.0, (1.62299, 58.2)),  # 1
    (34.266, 4.76, None),
    (93.71, 4.21, (1.7725, 49.6)),
    (-524.055, 9.95, None),
    (68.381, 1.5, (1.60562, 43.7)),  # 5
    (22.966, 7.04, None),
    (27.744, 6.32, (1.83481, 42.7)),
    (-106.109, 2.76, None),
    (-52.472, 3.53, (1.834, 37.2)),
    (-23.397, 1.1, (1.59551, 39.2)),  # 10
    (36.125, 3.72, None),
    (INF, 2.35, None),  # 12: stop
    (72.096, 2.3, (1.72916, 54.7)),
    (-124.797, 5.65, None),
    (-14.42, 1.0, (1.78472, 25.7)),  # 15
    (-102.223, 3.96, (1.83481, 42.7)),
    (-20.023, 0.2, None),
    (-58.818, 4.29, (1.58313, 59.4)),
    (-20.458, 37.591539, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -1.82729e-05, 3.11467e-08, -5.17296e-10, 2.93372e-12, -5.92984e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625688B2/embodiment-2")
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
