"""US9638837B2/example-4: miniature camera lens, 5 elements, 2.96 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.96 / 2.47
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.127, 0.371, (1.544, 55.57)),
    (-8.495, 0.024, None),
    (11.125, 0.23, (1.635, 23.97)),
    (1.469, 0.201, None),  # 5
    (7.08, 0.309, (1.544, 55.57)),
    (-5.825, 0.324, None),
    (-1.735, 0.316, (1.544, 55.57)),
    (-2.06, 0.211, None),
    (1.561, 0.54, (1.535, 56.16)),  # 10
    (1.017, 0.18, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.517, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.894, 1.501e-01, -1.209e-01, 5.423e-01, -1.799e+00, 7.787e-01, 0.0, 0.0),
    3: (0.0, 3.529e-01, -8.35e-01, -1.405e-01, 1.269e+00, -1.314e+00, 0.0, 0.0),
    4: (-94.17, 2.921e-01, -3.588e-01, -9.356e-01, 1.54e+00, 1.432e+00, -1.435e+00, 0.0),
    5: (0.0, -8.868e-03, 5.718e-01, -9.592e-01, 9.606e-01, 1.948e-01, -4.217e-01, 0.0),
    6: (72.0, -2.101e-01, 2.834e-01, 2.162e-01, 8.466e-01, -1.489e+00, 6.432e-01, 0.0),
    7: (50.51, -1.949e-01, 1.059e-01, 1.976e-01, -4.079e-01, 7.447e-01, 1.38e+00, 0.0),
    8: (-0.3949, 1.581e-01, -7.94e-01, 6.423e-01, -3.926e-01, -2.717e-01, 1.151e-01, -5.366e-01),
    9: (1.131, 3.46e-02, 1.066e-01, -1.839e-01, 3.955e-02, 2.668e-02, 1.482e-02, -2.354e-02),
    10: (-20.14, -2.564e-01, 1.139e-01, -9.099e-03, -7.088e-03, -2.805e-03, 2.194e-04, 4.311e-04),
    11: (-6.199, -1.603e-01, 8.129e-02, -3.247e-02, 5.892e-03, -2.741e-05, -1.314e-04, 2.717e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638837B2/example-4")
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
