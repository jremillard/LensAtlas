"""US8917455B2/embodiment-2: miniature camera lens, 7 elements, 3.754 mm, f/3.2. Optiland 0.7.1.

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
HALF_FIELD = 41.3455

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.1191, 0.55, (1.85135, 40.1)),  # 1
    (2.533, 0.5132, None),
    (3.1051, 0.8424, (1.82114, 24.06)),
    (5.5712, 3.931, None),
    (2.0868, 1.072, (1.59201, 67.02)),  # 5
    (-181.2845, 0.2, None),
    (INF, 0.0, None),  # 7: stop
    (5.2934, 0.6793, (1.85135, 40.1)),
    (-9.4008, 0.4687, (1.82114, 24.06)),
    (4.3096, 0.964, None),  # 10
    (-4.5361, 0.4, (1.77377, 47.17)),
    (-4863.2721, 1.581, None),
    (-15.0779, 0.896, (1.82114, 24.06)),
    (-4.9623, 0.2027, None),
    (INF, 0.3, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (9.975, 5.45942e-03, -1.17913e-03, 6.14112e-05),
    2: (0.028, -5.9245e-03, 3.5436e-03, -7.18809e-04),
    3: (-4.944, -2.93256e-03, 2.56724e-03, -1.5262e-04),
    4: (-16.419, -5.87501e-03, 9.32666e-04, 4.10944e-05),
    5: (-0.869, 3.97321e-03, 4.4662e-04, 3.23707e-04),
    6: (-9645.985, -2.36383e-02, 1.14055e-02, -2.04346e-03),
    8: (-2.017, -1.25319e-02, 1.0483e-02, -2.75134e-03),
    10: (-37.283, 8.97816e-02, -2.64567e-02, 2.13844e-02),
    11: (-3.217, 3.81585e-03, -1.49213e-02, 1.03508e-03),
    12: (-14369395.106, 1.4317e-02, -1.10677e-02, 1.12467e-03),
    13: (-1.99, 5.0005e-03, -1.15848e-03, 9.16097e-05),
    14: (-2.578, 1.1615e-02, -2.73641e-03, 1.80048e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917455B2/embodiment-2")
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
