"""US9575288B2/example-3: miniature camera lens, 5 elements, 2.87 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.43
HALF_FIELD = 38.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.217, 0.398, (1.544, 55.57)),
    (-11.026, 0.025, None),
    (18.803, 0.23, (1.635, 23.97)),
    (1.895, 0.244, None),  # 5
    (4.579, 0.268, (1.544, 55.57)),
    (5.612, 0.318, None),
    (-13.652, 0.366, (1.544, 55.57)),
    (-1.186, 0.303, None),
    (-32.328, 0.319, (1.535, 56.16)),  # 10
    (1.08, 0.13, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.538, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.363e-02, -1.964e-01, 5.783e-01, -1.515e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.721e-01, -3.654e-01, -9.929e-01, 9.838e-01, 0.0, 0.0, 0.0),
    4: (0.0, 1.735e-01, 2.194e-01, -2.366e+00, 3.204e+00, 0.0, 0.0, 0.0),
    5: (4.884, -7.584e-02, 3.681e-01, -8.029e-01, 4.585e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.923e-01, 1.87e-01, 3.952e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.115e-01, 2.024e-01, -4.073e-01, 8.494e-01, -4.706e-02, 0.0, 0.0),
    8: (0.0, 1.3e-01, -2.502e-01, -2.81e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.676, -1.524e-03, 3.748e-01, -6.173e-01, 3.694e-01, -8.437e-02, 0.0, 0.0),
    10: (-69.83, -3.372e-01, 2.256e-01, -6.736e-02, 8.398e-03, 0.0, 0.0, 0.0),
    11: (-7.567, -2.223e-01, 1.509e-01, -7.816e-02, 2.248e-02, -3.383e-03, 1.381e-04, 2.075e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575288B2/example-3")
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
