"""US9678306B2/example-5: miniature camera lens, 5 elements, 2.79 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.79 / 2.3
HALF_FIELD = 39.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.083, None),  # 1: stop
    (1.631, 0.344, (1.544, 55.57)),
    (2.516, 0.057, None),
    (1.851, 0.355, (1.544, 55.57)),
    (-18.415, 0.06, None),  # 5
    (-3.56, 0.19, (1.614, 25.58)),
    (8.52, 0.236, None),
    (INF, 0.228, (1.544, 55.57)),
    (INF, 0.17, None),
    (100.0, 0.472, (1.544, 55.57)),  # 10
    (-0.798, 0.066, None),
    (97.4943, 0.416, (1.535, 56.16)),
    (0.7102, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.546, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.84, 2.975e-01, -9.246e-01, 1.689e+00, -2.738e+00, 9.089e-01, -1.764e-01),
    3: (0.0, -3.67e-01, -5.333e-01, -8.243e-01, 4.297e+00, -8.083e+00, 6.222e+00),
    4: (0.0, -2.176e-01, -5.778e-01, 1.199e+00, -9.094e+00, 2.071e+01, -1.542e+01),
    5: (0.0, -1.654e-01, 6.986e-02, 5.091e-01, -4.473e+00, 6.355e+00, -2.929e+00),
    6: (-1.211, -3.374e-01, 1.589e-01, 2.073e+00, -4.748e+00, 3.348e+00, 0.0),
    7: (100.0, -1.004e-01, -4.343e-02, 5.764e-01, -7.692e-01, 3.433e-01, 0.0),
    8: (0.0, -1.367e-01, 1.488e-01, -1.049e+00, 2.515e+00, -2.702e+00, 1.075e+00),
    9: (0.0, -3.587e-01, 1.214e-01, 4.48e-02, 1.02e-01, 0.0, 0.0),
    10: (0.0, -1.444e-01, -2.202e-02, 9.519e-02, -3.684e-02, 0.0, 0.0),
    11: (-5.99, -1.503e-01, 4.896e-01, -7.689e-01, 6.194e-01, -2.221e-01, 2.482e-02),
    12: (0.0, -1.959e-01, -1.731e-02, 5.261e-02, -1.485e-03, 3.141e-04, -1.925e-03),
    13: (-5.659, -1.73e-01, 1.001e-01, -4.696e-02, 1.435e-02, -2.552e-03, 1.897e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678306B2/example-5")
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
