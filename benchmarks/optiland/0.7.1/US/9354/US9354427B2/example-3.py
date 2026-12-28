"""US9354427B2/example-3: miniature camera lens, 6 elements, 3.04 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.155, None),  # 1: stop
    (1.3713, 0.431, (1.544, 55.57)),
    (-90.0, 0.058, None),
    (14.5069, 0.19, (1.635, 23.91)),
    (1.912, 0.177, None),  # 5
    (1.9527, 0.258, (1.535, 56.16)),
    (3.1512, 0.443, None),
    (-2.0531, 0.47, (1.544, 55.57)),
    (-0.6543, 0.017, None),
    (2.5456, 0.29, (1.535, 56.16)),  # 10
    (0.7499, 0.302, None),
    (-2.7105, 0.195, (1.535, 56.16)),
    (-88.9484, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.592, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.5659, -4.803e-02, 4.93e-02, -6.383e-01, 8.364e-01, 9.253e-01, -2.96e+00),
    3: (0.0, -2.772e-01, 1.992e+00, -7.914e+00, 1.78e+01, -2.56e+01, 1.558e+01),
    4: (0.0, -5.245e-01, 3.697e+00, -1.223e+01, 2.417e+01, -3.265e+01, 2.091e+01),
    5: (-21.62, -1.352e-01, 1.603e+00, -4.061e+00, 5.862e+00, -6.945e+00, 4.41e+00),
    6: (0.0, -4.715e-01, 4.522e-01, -6.013e-01, 1.127e+00, -8.323e-01, 0.0),
    7: (0.0, -1.807e-01, -5.912e-03, -2.47e-01, 4.863e-01, 0.0, 0.0),
    8: (0.0, 1.24e-01, -5.705e-03, -4.473e-02, -1.349e-01, 1.001e-01, 0.0),
    9: (-4.486, -2.468e-01, 3.425e-01, -1.684e-01, 9.524e-02, -6.59e-02, 1.428e-02),
    10: (0.0, -3.354e-01, 7.921e-02, 2.146e-02, -1.326e-02, 3.203e-03, -9.607e-04),
    11: (-8.657, -2.095e-01, 1.026e-01, -4.281e-02, 1.4e-02, -3.099e-03, 2.889e-04),
    12: (0.0, 6.702e-02, -1.109e-02, -2.811e-04, 2.589e-04, 0.0, 0.0),
    13: (0.0, -1.832e-02, 2.848e-03, -1.247e-03, 1.156e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9354427B2/example-3")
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
