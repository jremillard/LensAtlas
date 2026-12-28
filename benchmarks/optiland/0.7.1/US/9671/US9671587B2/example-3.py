"""US9671587B2/example-3: miniature camera lens, 4 elements, 4.19 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.19 / 2
HALF_FIELD = 34.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.341, None),  # 1: stop
    (1.585, 0.669, (1.544, 55.57)),
    (-31.39, 0.024, None),
    (5.71, 0.206, (1.635, 23.91)),
    (1.861, 0.576, None),  # 5
    (INF, 0.488, (1.535, 56.16)),
    (INF, 0.371, None),
    (-4.732, 0.454, (1.544, 55.57)),
    (-1.338, 0.446, None),
    (90.0, 0.488, (1.535, 56.16)),  # 10
    (1.502, 0.23, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.743, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2422, 3.083e-03, -6.044e-03, -7.641e-03, 1.146e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -6.884e-02, 3.406e-01, -6.662e-01, 8.367e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.124e-01, 6.075e-01, -9.807e-01, 1.115e+00, -7.857e-01, 2.355e-01),
    5: (-3.606, -8.041e-02, 3.326e-01, -3.716e-01, 3.174e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.359e-01, 3.874e-03, -5.565e-02, 4.841e-02, -2.733e-02, 0.0),
    7: (0.0, -9.388e-02, -4.248e-02, -7.408e-03, 3.688e-03, 0.0, 0.0),
    8: (0.0, 6.244e-02, -3.247e-02, -2.286e-02, 9.756e-03, -1.882e-05, 0.0),
    9: (-3.928, -2.158e-02, 4.277e-02, -2.7e-02, 7.239e-03, -5.108e-04, 0.0),
    10: (0.0, -1.297e-01, 2.597e-02, 1.856e-03, -8.888e-04, 6.383e-05, 0.0),
    11: (-7.007, -8.544e-02, 2.733e-02, -7.062e-03, 1.044e-03, -7.548e-05, 1.848e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-3")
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
