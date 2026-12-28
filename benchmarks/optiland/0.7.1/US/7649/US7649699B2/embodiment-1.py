"""US7649699B2/embodiment-1: telephoto lens, 20 elements, 293.99 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 293.99 / 4.14
HALF_FIELD = 4.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (160.972, 8.58, (1.4887, 70.2)),  # 1
    (-222.609, 0.6, (1.6356, 22.7)),
    (-187.606, 0.1, (1.5648, 20)),
    (-207.717, 0.6, (1.6356, 22.7)),
    (-178.648, 0.1, (1.5648, 20)),  # 5
    (-189.59, 0.15, None),
    (112.991, 6.4, (1.487, 70.4)),
    (818.071, 0.1, (1.5425, 29)),
    (560.358, 0.4, (1.5532, 39.8)),
    (812.156, 7.61, None),  # 10
    (-220.209, 3.4, (1.7534, 27.5)),
    (422.242, 0.15, None),
    (55.406, 7.65, (1.487, 70.4)),
    (158.441, 11.28, None),
    (50.781, 3.0, (1.666, 47)),  # 15
    (36.905, 10.79, None),
    (INF, 0.0, None),  # 17: stop
    (INF, 4.0, None),
    (193.99, 3.72, (1.7473, 26.3)),
    (-119.286, 2.0, (1.885, 41)),  # 20
    (81.708, 30.56, None),
    (82.18, 1.6, (1.85, 23)),
    (32.099, 6.12, (1.7304, 52.4)),
    (-108.969, 0.15, None),
    (INF, 0.0, None),  # 25
    (69.749, 3.65, (1.872, 33.5)),
    (-114.699, 1.5, (1.7735, 50.3)),
    (28.66, 9.92, None),
    (-39.991, 1.5, (1.7043, 53.8)),
    (792.944, 0.82, None),  # 30
    (67.681, 7.81, (1.6192, 34.7)),
    (-27.416, 1.8, (1.8207, 45.8)),
    (-61.207, 83.95, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.42536, 7.8768e-09, 2.2046e-12, 2.8013e-15, -5.8089e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7649699B2/embodiment-1")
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
