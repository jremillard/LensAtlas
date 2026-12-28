"""US9625688B2/embodiment-1: camera lens, 10 elements, 34.49 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 34.49 / 2.05
HALF_FIELD = 32.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (107.841, 2.0, (1.48749, 70.2)),  # 1
    (36.325, 3.37, None),
    (60.9, 4.53, (1.7725, 49.6)),
    (253.393, 9.91, None),
    (478.362, 1.5, (1.58144, 40.8)),  # 5
    (19.063, 9.05, None),
    (32.422, 4.55, (1.883, 40.8)),
    (-98.623, 3.98, None),
    (-54.46, 3.64, (1.883, 40.8)),
    (-20.463, 1.0, (1.61293, 37)),  # 10
    (63.422, 3.24, None),
    (INF, 2.68, None),  # 12: stop
    (69.18, 2.29, (1.6968, 55.5)),
    (-128.073, 5.46, None),
    (-15.746, 0.95, (1.738, 32.3)),  # 15
    (-131.434, 4.37, (1.59522, 67.7)),
    (-18.862, 0.2, None),
    (-91.82, 3.48, (1.58313, 59.4)),
    (-23.365, 38.300742, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.49529e-05, 4.91763e-09, -4.11063e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625688B2/embodiment-1")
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
