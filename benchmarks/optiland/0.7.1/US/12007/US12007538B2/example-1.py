"""US12007538B2/example-1: camera lens, 14 elements, 35 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 35 / 1.42
HALF_FIELD = 31.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (209.285, 1.8, (1.61602, 61.9)),  # 1
    (30.0, 5.43, None),
    (66.538, 8.76, (2.001, 29.1)),
    (-99.347, 1.5, (1.63624, 26.7)),
    (103.44, 5.0, None),  # 5
    (-96.421, 1.5, (1.58457, 31.1)),
    (91.325, 5.0, None),
    (72.037, 5.0, (1.77076, 46.6)),
    (-415.399, 5.0, None),
    (-36.664, 2.0, (1.61272, 29.5)),  # 10
    (52.878, 8.7, (1.72763, 54.7)),
    (-48.216, 5.0, None),
    (INF, 1.5, None),  # 13: stop
    (29.908, 8.16, (1.7302, 54.4)),
    (-535.12, 0.1, None),  # 15
    (49.84, 4.7, (1.95906, 17.5)),
    (-211.981, 1.5, (1.86326, 22.1)),
    (30.0, 11.84, None),
    (-23.761, 1.5, (1.72387, 25.6)),
    (-196.275, 0.1, None),  # 20
    (107.513, 6.54, (1.79872, 42.7)),
    (-24.651, 2.0, None),
    (-44.747, 4.45, (1.44023, 89.7)),
    (-22.869, 0.53, None),
    (-32.794, 1.5, (2.001, 29.1)),  # 25
    (-200.0, 11.56, None),
    (INF, 1.6, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.12947e-06, -8.16034e-10, 3.35328e-12, -1.4507e-14),
    18: (0.0, 1.2096e-05, 1.61249e-08, 1.56392e-10, 0.0),
    21: (0.0, -2.86484e-06, 3.12263e-08, 0.0, 0.0),
    22: (0.0, 1.48443e-05, 6.99081e-09, 9.72512e-11, 0.0),
    25: (0.906819, -6.61308e-06, -8.38243e-10, -7.6171e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12007538B2/example-1")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
