"""US10379325B2/example-2: camera lens, 14 elements, 34.63 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 34.63 / 1.45
HALF_FIELD = 31.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.155, 2.3, (1.58313, 59.38)),  # 1
    (26.439, 13.17, None),
    (-70.966, 2.0, (1.48749, 70.23)),
    (82.436, 2.5, None),
    (907.063, 7.56, (2.001, 29.13)),  # 5
    (-62.566, 2.01, None),
    (-42.191, 2.2, (1.76182, 26.52)),
    (403.338, 1.19, None),
    (70.579, 8.15, (1.91082, 35.25)),
    (-77.23, 0.15, None),  # 10
    (274.921, 8.82, (1.59522, 67.74)),
    (-32.028, 1.8, (1.67542, 34.82)),
    (-287.503, 7.2, None),
    (49.369, 5.46, (1.91082, 35.25)),
    (-202.046, 1.56, None),  # 15
    (-170.231, 1.6, (1.67542, 34.82)),
    (25.76, 2.76, (1.72916, 54.68)),
    (34.562, 5.93, None),
    (INF, 7.07, None),  # 19: stop
    (-21.926, 3.32, (1.497, 81.54)),  # 20
    (-17.142, 1.6, (1.8, 29.84)),
    (-70.57, 0.15, None),
    (111.677, 7.23, (1.59522, 67.74)),
    (-30.044, 0.15, None),
    (-152.673, 5.22, (1.85135, 40.1)),  # 25
    (-38.596, 38.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.04435e-06, -2.0631e-09, 5.32852e-13, -4.53635e-15),
    25: (0.0, -7.68375e-06, -2.55253e-09, 1.22839e-12, -1.12763e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379325B2/example-2")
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
