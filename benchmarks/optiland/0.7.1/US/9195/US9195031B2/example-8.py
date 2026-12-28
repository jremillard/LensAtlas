"""US9195031B2/example-8: miniature camera lens, 5 elements, 3.41 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.41 / 2.24
HALF_FIELD = 39.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.524, 0.508, (1.544, 55.57)),
    (38.148, 0.056, None),
    (17.629, 0.229, (1.635, 23.97)),
    (2.156, 0.216, None),  # 5
    (2.216, 0.309, (1.544, 55.57)),
    (3.859, 0.49, None),
    (-2.974, 0.553, (1.544, 55.57)),
    (-0.813, 0.206, None),
    (-20.439, 0.378, (1.535, 56.16)),  # 10
    (0.973, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2244, -1.043e-02, -4.942e-02, 1.339e-02, -1.003e-01, 3.042e-01, -4.1e-01),
    3: (0.0, -2.143e-01, 1.012e+00, -2.884e+00, 4.539e+00, -4.551e+00, 1.966e+00),
    4: (0.0, -3.155e-01, 1.639e+00, -4.118e+00, 6.281e+00, -6.306e+00, 2.948e+00),
    5: (-10.97, -1.066e-01, 8.038e-01, -1.366e+00, 1.539e+00, -1.367e+00, 6.429e-01),
    6: (0.0, -2.504e-01, 1.299e-01, -9.426e-02, 1.765e-01, -1.021e-01, 0.0),
    7: (0.0, -1.028e-01, -1.514e-02, -7.072e-02, 8.306e-02, 0.0, 0.0),
    8: (0.0, -1.293e-02, 6.409e-02, -3.081e-02, -4.417e-02, 2.357e-02, 0.0),
    9: (-3.523, -1.407e-01, 1.22e-01, -3.18e-02, 2.362e-02, -1.486e-02, 2.515e-03),
    10: (0.0, -1.208e-01, 3.208e-02, 6.007e-03, -3.603e-03, 5.28e-04, -2.564e-05),
    11: (-7.318, -1.106e-01, 4.74e-02, -1.614e-02, 3.435e-03, -4.287e-04, 2.416e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-8")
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
