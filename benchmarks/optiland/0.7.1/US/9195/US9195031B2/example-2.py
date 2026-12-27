"""US9195031B2/example-2: miniature camera lens, 5 elements, 3.8 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 2.29
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.254, None),  # 1: stop
    (1.412, 0.564, (1.544, 55.57)),
    (16.003, 0.042, None),
    (19.14, 0.257, (1.635, 23.97)),
    (2.615, 0.342, None),  # 5
    (5.119, 0.294, (1.544, 55.57)),
    (7.292, 0.506, None),
    (-2.747, 0.578, (1.544, 55.57)),
    (-0.844, 0.2, None),
    (-12.764, 0.393, (1.544, 55.57)),  # 10
    (1.078164, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.767, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.295, -1.546e-02, -2.995e-03, 2.229e-02, -1.921e-01, 3.577e-01, -2.768e-01),
    3: (0.0, -3.274e-01, 1.234e+00, -2.733e+00, 4.183e+00, -4.412e+00, 1.978e+00),
    4: (0.0, -3.997e-01, 1.729e+00, -3.935e+00, 6.156e+00, -6.307e+00, 2.824e+00),
    5: (-2.182, -1.213e-01, 6.981e-01, -1.244e+00, 1.659e+00, -1.415e+00, 6.238e-01),
    6: (0.0, -2.305e-01, 2.058e-02, -1.007e-01, 2.595e-01, -4.124e-01, 3.359e-01),
    7: (0.0, -1.519e-01, 7.232e-03, -1.809e-01, 3.617e-01, -3.898e-01, 1.922e-01),
    8: (0.0, 3.251e-03, -1.78e-02, 2.966e-02, -4.67e-02, 9.443e-03, 4.124e-03),
    9: (-3.451, -1.105e-01, 7.627e-02, -2.973e-02, 2.637e-02, -1.313e-02, 1.99e-03),
    10: (0.0, -9.794e-02, 2.486e-02, 5.651e-03, -3.392e-03, 5.61e-04, -3.217e-05),
    11: (-8.551, -1.009e-01, 4.339e-02, -1.527e-02, 3.392e-03, -4.369e-04, 2.508e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-2")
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
