"""US11971607B2/example-3: camera lens, 18 elements, 27.15 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 27.15 / 1.24
HALF_FIELD = 38.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.64, 3.0, (1.58313, 59.4)),  # 1
    (22.589, 10.5, None),
    (154.709, 1.8, (1.43875, 94.7)),
    (51.963, 2.45, None),
    (137.008, 4.99, (2.0509, 26.9)),  # 5
    (-80.946, 1.9, (1.60342, 38)),
    (78.372, 7.71, None),
    (-31.876, 2.0, (1.84666, 23.8)),
    (-53.441, 0.2, None),
    (206.499, 11.57, (1.804, 46.5)),  # 10
    (-25.972, 2.0, (1.6727, 32.1)),
    (-68.758, 3.54, None),
    (84.804, 4.83, (2.0509, 26.9)),
    (-182.815, 0.15, None),
    (58.378, 7.41, (1.43875, 94.7)),  # 15
    (-63.46, 1.7, (1.738, 32.3)),
    (40.508, 7.38, None),
    (INF, 9.21, None),  # 18: stop
    (-43.165, 6.62, (1.43875, 94.7)),
    (-19.537, 1.4, (1.738, 32.3)),  # 20
    (-69.041, 0.2, None),
    (55.118, 10.36, (1.43875, 94.7)),
    (-38.085, 0.2, None),
    (305.015, 5.39, (1.85135, 40.1)),
    (-60.849, 1.2, None),  # 25
    (79.861, 6.81, (2.0509, 26.9)),
    (-73.677, 1.7, (1.738, 32.3)),
    (33.208, 2.95, None),
    (68.856, 12.74, (1.43875, 94.7)),
    (-24.165, 1.6, (1.834, 37.2)),  # 30
    (-107.315, 13.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.51278e-06, -4.93581e-09, -9.79334e-12, 2.74976e-14, -7.88423e-17),
    24: (0.0, -5.43925e-06, -2.67844e-10, 1.15219e-12, -1.07823e-14, 1.0765e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11971607B2/example-3")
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
