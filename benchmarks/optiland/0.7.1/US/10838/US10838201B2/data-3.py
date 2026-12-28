"""US10838201B2/data-3: camera lens, 15 elements, 49.66 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 49.66 / 1.24
HALF_FIELD = 23.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (223.541, 6.85, (1.804, 46.58)),  # 1
    (-51.775, 1.5, (1.738, 32.26)),
    (56.579, 0.2, None),
    (33.983, 7.65, (1.95375, 32.32)),
    (191.944, 0.4, None),  # 5
    (36.354, 1.4, (1.65412, 39.68)),
    (23.649, 9.58, None),
    (-80.008, 1.3, (1.66565, 35.64)),
    (39.501, 5.15, (2.001, 29.13)),
    (-883.91, 2.04, None),  # 10
    (INF, 4.14, None),  # 11: stop
    (-70.654, 8.52, (1.59522, 67.74)),
    (-19.484, 1.2, (1.738, 32.26)),
    (317.429, 0.2, None),
    (68.67, 9.16, (1.76385, 48.51)),  # 15
    (-36.752, 1.3, (1.66565, 35.64)),
    (128.305, 1.21, None),
    (177.452, 7.4, (1.883, 40.76)),
    (-48.513, 1.0, None),
    (58.02, 9.9, (1.883, 40.76)),  # 20
    (-44.927, 1.43, (1.66565, 35.64)),
    (42.504, 7.2, None),
    (-47.989, 1.4, (1.6134, 44.27)),
    (65.04, 5.0, (1.854, 40.38)),
    (-233.207, 13.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.2126e-06, -3.55131e-09, -8.76822e-12, 8.3978e-15),
    18: (0.0, -4.66481e-06, -2.24063e-09, -2.58094e-12, 1.31311e-15),
    19: (0.0, -1.33031e-06, -2.62278e-09, -1.55136e-12, 0.0),
    25: (0.0, 3.57096e-06, 5.74477e-10, 1.72057e-12, 2.16305e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10838201B2/data-3")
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
