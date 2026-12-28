"""US8861085B2/example-1: camera lens, 9 elements, 28.5 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 28.5 / 2.86
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.071, 2.86, (1.48749, 70.2)),  # 1
    (158.1, 0.2, None),
    (43.719, 1.5, (1.62041, 60.3)),
    (21.265, 4.81, None),
    (94.052, 1.5, (1.51633, 64.1)),  # 5
    (18.646, 13.04, None),
    (26.888, 5.05, (1.834, 37.2)),
    (-27.438, 1.6, (1.72151, 29.2)),
    (155.342, 3.59, None),
    (371.856, 2.01, (1.72916, 54.7)),  # 10
    (-174.698, 1.8, None),
    (INF, 6.0, None),  # 12: stop
    (-15.255, 2.25, (1.7552, 27.5)),
    (-154.557, 3.42, (1.6516, 58.5)),
    (-19.143, 0.2, None),  # 15
    (-144.933, 3.21, (1.58313, 59.4)),
    (-22.756, 38.04, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.36449e-05, -4.91702e-09, -1.28509e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861085B2/example-1")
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
