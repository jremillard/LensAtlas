"""US8564888B2/embodiment-1: miniature camera lens, 7 elements, 3.754 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.754 / 3.2
HALF_FIELD = 41.414

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.7496, 0.5421, (1.9027, 31)),  # 1
    (2.618, 0.5723, None),
    (3.56, 0.7172, (2.10223, 16.77)),
    (5.642, 3.941, None),
    (2.1763, 0.9187, (1.59201, 67.02)),  # 5
    (-44.5379, 0.2, None),
    (INF, 0.0, None),  # 7: stop
    (5.9838, 0.6894, (1.85135, 40.1)),
    (-6.5431, 0.5215, (1.82114, 24.06)),
    (5.0933, 1.025, None),  # 10
    (-4.9399, 0.4461, (1.77377, 47.17)),
    (53.653, 1.611, None),
    (-14.4249, 0.8801, (1.82114, 24.06)),
    (-5.067, 0.2353, None),
    (INF, 0.3, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-224.489, 6.10008e-03, -1.22957e-03, 5.75218e-05),
    2: (0.086, -6.58139e-03, 3.39688e-03, -7.32903e-04),
    3: (-6.605, -3.67877e-03, 1.95938e-03, -8.93682e-05),
    4: (-21.342, -4.83678e-03, 6.39538e-04, 5.70942e-05),
    5: (-0.989, 2.50732e-03, 7.21049e-04, 3.61962e-04),
    6: (-791.631, -1.12792e-02, 8.9354e-03, -1.87646e-03),
    8: (4.845, -9.49342e-04, 9.01956e-03, -2.80204e-03),
    10: (-32.788, 6.96684e-02, -4.68501e-03, 9.73012e-03),
    11: (-3.112, 3.30281e-03, -6.05974e-03, -4.24602e-03),
    12: (-40363.004, 2.29435e-02, -1.24625e-02, 9.19254e-04),
    13: (-1.394, 4.97914e-03, -1.14929e-03, 9.38867e-05),
    14: (-2.722, 1.16889e-02, -2.73333e-03, 1.79573e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8564888B2/embodiment-1")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
