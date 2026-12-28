"""US12461350B2/example-1: camera lens, 15 elements, 51.6 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.6 / 1.24
HALF_FIELD = 22.605

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.1599, 5.029, (2.001, 29.13)),  # 1
    (127.5151, 1.8, (1.55298, 55.07)),
    (35.1392, 14.189, None),
    (-56.1652, 1.8, (1.64769, 33.72)),
    (42.9009, 9.051, (1.67769, 52.63)),  # 5
    (-921.8234, 0.5, None),
    (74.0391, 9.365, (1.95375, 32.32)),
    (-92.6044, 0.5, None),
    (109.3348, 9.212, (1.59319, 67.9)),
    (-51.0511, 1.8, (1.64769, 33.72)),  # 10
    (61.7478, 5.999, None),
    (INF, 12.335, None),  # 12: stop
    (-36.7001, 1.8, (1.673, 38.26)),
    (41.7922, 10.702, (1.59319, 67.9)),
    (-62.0087, 0.5, None),  # 15
    (118.0252, 5.854, (1.618, 63.34)),
    (-127.5221, 0.5, None),
    (65.5019, 8.116, (1.95375, 32.32)),
    (-76.2267, 0.5, None),
    (-316.849, 4.22, (1.59319, 67.9)),  # 20
    (-69.8142, 1.8, (1.6727, 32.18)),
    (38.0614, 4.442, None),
    (137.0773, 6.948, (2.001, 29.13)),
    (-54.5598, 10.0, (1.80301, 25.53)),
    (100.0, 17.51231, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.1111e-06, -1.42339e-10, -4.30718e-14, 5.6738e-17, 0.0),
    19: (0.0, 2.87062e-06, -1.16915e-09, 2.36505e-13, 1.6395e-16, 0.0),
    25: (0.0, 2.57845e-06, -1.13034e-10, 1.28943e-11, -2.8057e-14, 3.0303e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12461350B2/example-1")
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
