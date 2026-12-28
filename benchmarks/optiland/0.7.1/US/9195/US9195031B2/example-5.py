"""US9195031B2/example-5: miniature camera lens, 5 elements, 3.81 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.245, None),  # 1: stop
    (1.418, 0.572, (1.544, 55.57)),
    (-45.862, 0.064, None),
    (99.0, 0.23, (1.635, 23.97)),
    (2.74, 0.442, None),  # 5
    (15.65, 0.252, (1.635, 23.97)),
    (10.159, 0.266, None),
    (-2.611, 0.664, (1.544, 55.57)),
    (-0.888, 0.347, None),
    (-8.976, 0.291, (1.544, 55.57)),  # 10
    (1.331, 0.26, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.695, 2.404e-01, -1.913e-01, 1.639e-01, -7.624e-02, -6.214e-02, 0.0),
    3: (0.0, 7.778e-03, 8.253e-03, -2.85e-01, 3.857e-01, -3.106e-01, 1.027e-01),
    4: (0.0, 4.809e-02, -3.102e-02, 1.149e-01, -5.601e-01, 8.083e-01, -3.082e-01),
    5: (6.149, 7.564e-03, 8.44e-02, -2.866e-02, -2.116e-01, 3.133e-01, -3.644e-02),
    6: (0.0, -2.12e-01, -1.199e-01, 3.009e-01, -2.155e-01, 0.0, 0.0),
    7: (46.18, -1.886e-01, -4.828e-02, 1.149e-01, -4.127e-02, 1.093e-02, 0.0),
    8: (1.462, -9.911e-03, 8.133e-02, -1.575e-01, 1.969e-01, -9.893e-02, 1.693e-02),
    9: (-3.378, -1.238e-01, 1.459e-01, -8.49e-02, 4.023e-02, -1.075e-02, 8.891e-04),
    10: (0.0, -2.951e-03, -2.167e-02, 8.604e-03, -6.228e-04, -1.23e-04, 1.53e-05),
    11: (-10.08, -6.203e-02, 1.586e-02, -4.856e-03, 9.927e-04, -1.24e-04, 7.588e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-5")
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
