"""US11169363B2/example-5: miniature camera lens, 7 elements, 4.21 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.21 / 2.13
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.8601, 0.24, (1.544, 55.57)),  # 1
    (9.8706, 0.19, None),
    (INF, -0.15, None),  # 3: stop
    (4.2527, 0.5253, (1.544, 55.57)),
    (-8.0121, 0.033, None),  # 5
    (4.4226, 0.24, (1.671, 19.24)),
    (2.2934, 0.5798, None),
    (5.9367, 0.24, (1.635, 23.97)),
    (5.0517, 0.2821, None),
    (-2.7123, 0.4528, (1.544, 55.57)),  # 10
    (-1.5814, 0.03, None),
    (110.7996, 0.4422, (1.65, 21.54)),
    (-386.2523, 0.3341, None),
    (3.2983, 0.4882, (1.544, 55.57)),
    (1.2815, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.119618, -7.58426e-02, -6.039722e-02, 7.129003e-02, -4.673708e-02, 2.077377e-02, -3.946518e-03, 0.0),
    2: (0.0, 4.212414e-02, -1.144875e-01, 6.549679e-02, -3.958054e-02, 2.666707e-02, -7.073556e-03, 0.0),
    4: (13.2388, 1.661576e-01, -8.533486e-02, 3.09331e-02, -2.883378e-02, 9.995412e-03, 0.0, 0.0),
    5: (0.0, -2.941222e-02, 1.400833e-01, -1.463996e-01, 6.242907e-02, -3.192561e-02, 2.640954e-02, 0.0),
    6: (0.0, -8.855759e-02, 2.090077e-01, -2.067023e-01, 5.009526e-02, 2.23609e-02, 6.741982e-04, 0.0),
    7: (-5.770253, 1.602557e-02, 6.848954e-02, 2.667041e-02, -8.505825e-02, 3.610562e-02, 1.76361e-02, 0.0),
    8: (0.0, -1.6656e-01, 1.561221e-01, -2.557359e-01, 2.214793e-01, -8.311034e-02, 4.501481e-03, 2.945119e-03),
    9: (0.0, -1.595458e-01, 9.965457e-02, -7.869376e-02, -1.05878e-02, 4.657178e-02, -2.20051e-02, 3.540119e-03),
    10: (-2.669948, -1.142745e-01, 1.388004e-01, -1.182545e-01, 5.291877e-02, -7.601432e-03, 0.0, 0.0),
    11: (-1.376121, -9.623048e-02, 1.748223e-01, -2.981512e-01, 3.010704e-01, -1.554546e-01, 4.003229e-02, -4.096957e-03),
    12: (0.0, 7.144468e-02, -1.250066e-01, 7.822683e-02, -2.693368e-02, 3.510244e-03, 7.511942e-05, -3.028343e-05),
    13: (0.0, 6.20317e-02, -1.047211e-01, 6.673987e-02, -2.4777e-02, 5.050589e-03, -5.134509e-04, 1.995363e-05),
    14: (-0.07901102, -2.950687e-01, 1.208786e-01, -3.649851e-02, 8.8401e-03, -1.405462e-03, 1.207896e-04, -4.18053e-06),
    15: (-4.970906, -1.393296e-01, 6.486657e-02, -2.114458e-02, 4.264996e-03, -4.984456e-04, 3.027275e-05, -7.261609e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11169363B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
