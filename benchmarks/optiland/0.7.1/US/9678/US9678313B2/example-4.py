"""US9678313B2/example-4: miniature camera lens, 6 elements, 3.03 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.03 / 2
HALF_FIELD = 37.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.208, None),  # 1: stop
    (1.3099, 0.444, (1.544, 55.57)),
    (9.4262, 0.084, None),
    (5.696, 0.185, (1.635, 23.91)),
    (1.6352, 0.161, None),  # 5
    (2.2921, 0.324, (1.535, 56.16)),
    (-90.0, 0.368, None),
    (-1.4058, 0.493, (1.544, 55.57)),
    (-0.7785, 0.015, None),
    (3.1233, 0.364, (1.535, 56.16)),  # 10
    (1.2069, 0.282, None),
    (-1.9909, 0.202, (1.535, 56.16)),
    (-90.0, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.449, -1.184e-01, 1.481e-01, -9.474e-01, 9.585e-01, 9.423e-01, -2.839e+00),
    3: (0.0, -3.19e-01, 2.059e+00, -7.415e+00, 1.734e+01, -2.544e+01, 1.524e+01),
    4: (0.0, -6.755e-01, 3.825e+00, -1.175e+01, 2.402e+01, -3.313e+01, 2.035e+01),
    5: (-16.87, -1.772e-01, 1.703e+00, -3.927e+00, 5.926e+00, -7.209e+00, 4.51e+00),
    6: (0.0, -3.241e-01, 4.171e-01, -6.59e-01, 1.271e+00, -8.058e-01, 0.0),
    7: (0.0, -8.044e-02, 2.924e-02, -3.955e-01, 5.636e-01, 0.0, 0.0),
    8: (0.0, 1.995e-01, -1.69e-01, 1.705e-01, -1.021e-01, 1.693e-03, 0.0),
    9: (-4.031, -2.473e-01, 3.123e-01, -1.793e-01, 1.159e-01, -5.39e-02, 5.944e-03),
    10: (0.0, -3.32e-01, 7.333e-02, -1.069e-02, -1.693e-02, 3.76e-03, 3.89e-03),
    11: (-13.51, -1.637e-01, 8.341e-02, -3.566e-02, 1.2e-02, -3.468e-03, 4.64e-04),
    12: (0.0, 1.394e-01, -3.01e-02, -7.976e-04, 1.262e-03, 0.0, 0.0),
    13: (0.0, -8.075e-03, -9.692e-03, 8.946e-04, 1.651e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678313B2/example-4")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
