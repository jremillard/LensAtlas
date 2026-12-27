"""US9798116B2/example-5: miniature camera lens, 5 elements, 4.16 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.16 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.299, None),  # 1: stop
    (1.619, 0.522, (1.544, 55.57)),
    (7.865, 0.126, None),
    (2.737, 0.22, (1.639, 23.23)),
    (1.678, 0.456, None),  # 5
    (-14.973, 0.36, (1.544, 55.57)),
    (-2.552, 0.453, None),
    (-0.805, 0.351, (1.639, 23.23)),
    (-1.138, 0.035, None),
    (2.288, 1.269, (1.544, 55.57)),  # 10
    (2.188, 0.2, None),
    (INF, 0.2, (1.535, 55.66)),
    (INF, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.451, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.775e-03, 3.436e-02, -5.522e-02, 6.881e-05, 9.966e-02, -7.794e-02, 0.0),
    3: (-1.592, -7.694e-02, 1.107e-01, -7.825e-02, -1.783e-02, 4.318e-02, -3.982e-02, 0.0),
    4: (-23.41, -1.26e-01, 1.146e-01, 1.4e-02, -1.43e-01, 4.329e-02, 1.527e-02, 0.0),
    5: (-7.96, 2.184e-04, 2.768e-02, 1.371e-01, -2.416e-01, 1.558e-01, -2.441e-02, 0.0),
    6: (0.0, -9.638e-02, -3.27e-02, 4.02e-02, -4.716e-03, 2.076e-02, 6.126e-02, -4.84e-02),
    7: (3.448, -2.532e-02, -3.623e-02, 3.471e-02, 4.44e-02, -1.989e-04, 1.857e-03, 0.0),
    8: (-3.751, -7.993e-02, -9.851e-03, 1.205e-01, -4.72e-02, -7.712e-03, 3.133e-03, 6.918e-04),
    9: (-0.7262, 1.167e-01, -3.821e-02, 2.258e-02, 9.711e-03, -3.071e-03, -2.652e-03, 7.605e-04),
    10: (-25.96, -1.127e-01, 6.623e-02, -4.194e-02, 2.106e-02, -5.881e-03, 8.25e-04, -4.611e-05),
    11: (-10.41, -4.821e-02, 1.759e-02, -7.469e-03, 2.171e-03, -3.86e-04, 3.81e-05, -1.572e-06),
    12: (0.0, -5.471e-04, -3.314e-04, -1.474e-05, 4.112e-06, 0.0, 0.0, 0.0),
    13: (0.0, 3.6e-03, -6.68e-04, -1.517e-05, 3.031e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9798116B2/example-5")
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
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
