"""US9880372B2/example-4: miniature camera lens, 5 elements, 3.08 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.08 / 2.46
HALF_FIELD = 44.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.012, None),  # 1: stop
    (2.518, 0.543, (1.535, 56.16)),
    (-2.928, 0.242, None),
    (-1.868, 0.22, (1.614, 25.58)),
    (-14.988, 0.094, None),  # 5
    (13.008, 0.321, (1.544, 55.57)),
    (-11.467, 0.181, None),
    (-2.686, 0.425, (1.544, 55.57)),
    (-0.996, 0.344, None),
    (3.579, 0.545, (1.544, 55.57)),  # 10
    (0.944, 0.34, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.174e-01, -1.451e-01, 2.008e-02, -6.69e-01, 2.332e-01, 0.0, 0.0),
    3: (0.0, -2.682e-01, -7.935e-02, 1.12e-01, -1.873e-01, 2.624e-01, -3.913e-01, 0.0),
    4: (0.0, -2.764e-01, 4.359e-01, 1.014e-01, -7.993e-02, -2.473e-01, 1.552e-01, 0.0),
    5: (0.0, -1.43e-01, 2.807e-01, 2.606e-02, -2.738e-01, 1.553e-01, -3.702e-02, 0.0),
    6: (0.0, -1.208e-01, -2.874e-02, 2.327e-01, -1.798e-01, 5.165e-02, -1.377e-02, 0.0),
    7: (0.0, -1.3e-01, 4.789e-02, 1.578e-02, 4.886e-03, -1.001e-03, 3.494e-03, 0.0),
    8: (0.0, 2.855e-02, 1.061e-02, 3.917e-04, 3.654e-03, 1.26e-03, -2.751e-03, 0.0),
    9: (-0.8359, 2.259e-01, -1.32e-01, 1.212e-01, -5.318e-02, 1.426e-02, 4.007e-03, -3.018e-03),
    10: (0.0, -1.681e-01, 4.44e-02, -2.493e-02, 1.254e-02, -3.007e-03, 4.904e-04, -5.294e-05),
    11: (-4.449, -8.413e-02, 3.294e-02, -1.204e-02, 3.033e-03, -5.141e-04, 5.107e-05, -2.176e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9880372B2/example-4")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
