"""US8917455B2/embodiment-4: miniature camera lens, 7 elements, 3.754 mm, f/3.2. Optiland 0.7.1.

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
HALF_FIELD = 41.4525

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.9824, 0.4982, (1.9027, 31)),  # 1
    (2.6593, 0.5867, None),
    (3.7965, 0.6883, (2.10223, 16.77)),
    (5.943, 3.931, None),
    (2.1596, 0.9525, (1.59201, 67.02)),  # 5
    (-48.6138, 0.2, None),
    (INF, 0.0, None),  # 7: stop
    (6.5103, 0.6801, (1.85135, 40.1)),
    (-7.3491, 0.5708, (1.82114, 24.06)),
    (5.5872, 1.026, None),  # 10
    (-4.6844, 0.4504, (1.77377, 47.17)),
    (100.7637, 1.626, None),
    (-13.7627, 0.8839, (1.9027, 31)),
    (-5.1236, 0.2065, None),
    (INF, 0.3, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-397.963, 6.59381e-03, -1.17236e-03, 5.02427e-05),
    2: (0.088, -6.56207e-03, 3.84046e-03, -7.40701e-04),
    3: (-7.634, -3.69106e-03, 1.79132e-03, -1.86618e-04),
    4: (-23.212, -5.6226e-03, 5.95203e-04, -6.89594e-05),
    5: (-0.956, 2.77532e-03, 7.11842e-04, 9.68824e-05),
    6: (218.608, -1.28903e-02, 7.79247e-03, -1.56315e-03),
    8: (0.801, -2.76409e-03, 7.97038e-03, -2.01303e-03),
    10: (-38.926, 6.44034e-02, -6.22281e-03, 1.13101e-02),
    11: (-3.245, 4.36822e-03, -5.62552e-03, -2.76127e-03),
    12: (-575054.125, 1.94775e-02, -8.94047e-03, 3.15805e-04),
    13: (-0.78, 4.95196e-03, -1.14942e-03, 9.4315e-05),
    14: (-2.819, 1.17394e-02, -2.72948e-03, 1.79738e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917455B2/embodiment-4")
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
