"""US10754169B2/embodiment-4: camera lens, 15 elements, 84 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84 / 1.45
HALF_FIELD = 14.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.898, 5.5, (2.001, 29.1)),  # 1
    (121.347, 0.15, None),
    (60.105, 9.32, (1.43875, 94.9)),
    (444.575, 0.15, None),
    (54.868, 4.17, (1.76385, 48.5)),  # 5
    (78.619, 2.65, None),
    (230.427, 1.8, (1.738, 32.3)),
    (34.71, 18.99, None),
    (67.494, 1.2, (1.76182, 26.5)),
    (27.221, 9.15, (1.8515, 40.8)),  # 10
    (273.577, 2.5, None),
    (INF, 1.5, None),  # 12: stop
    (251.3, 1.0, (1.76182, 26.5)),
    (39.817, 5.93, None),
    (-58.186, 1.0, (1.65412, 39.7)),  # 15
    (46.779, 5.2, (1.92286, 20.9)),
    (-357.384, 1.24, None),
    (99.843, 8.01, (1.497, 81.5)),
    (-33.678, 1.2, (1.69895, 30.1)),
    (45.038, 4.34, (1.91082, 35.3)),  # 20
    (186.083, 0.73, None),
    (138.779, 7.29, (2.001, 29.1)),
    (-39.345, 1.4, (1.68893, 31.1)),
    (33.729, 8.54, (1.8322, 40.1)),
    (-224.48, 37.99, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (35.2232, 3.1456e-06, 1.32292e-09, -1.17149e-12, 1.73525e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-4")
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
