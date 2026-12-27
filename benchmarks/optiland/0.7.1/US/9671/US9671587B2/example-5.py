"""US9671587B2/example-5: miniature camera lens, 4 elements, 3.88 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.1
HALF_FIELD = 36.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.312, None),  # 1: stop
    (1.567, 0.534, (1.544, 55.57)),
    (-48.853, 0.03, None),
    (5.406, 0.19, (1.635, 23.91)),
    (1.924, 0.544, None),  # 5
    (INF, 0.432, (1.535, 56.16)),
    (INF, 0.326, None),
    (-6.941, 0.367, (1.544, 55.57)),
    (-1.516, 0.783, None),
    (-3.8, 0.388, (1.535, 56.16)),  # 10
    (2.532, 0.16, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.541, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3238, 1.303e-03, -1.657e-02, 1.191e-02, -1.644e-02, 1.95e-02, -1.568e-02),
    3: (0.0, -7.482e-02, 3.419e-01, -6.905e-01, 8.565e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.154e-01, 6.084e-01, -1.009e+00, 1.144e+00, -7.857e-01, 2.355e-01),
    5: (-2.783, -9.312e-02, 3.238e-01, -3.404e-01, 2.918e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.565e-01, 1.97e-02, -5.748e-02, 3.412e-02, -2.733e-02, 0.0),
    7: (0.0, -1.516e-01, -3.383e-02, -1.25e-02, -1.59e-03, 0.0, 0.0),
    8: (0.0, 1.055e-02, -3.004e-02, -2.477e-02, 9.263e-03, 1.102e-03, 0.0),
    9: (-4.28, -2.766e-02, 5.24e-02, -2.761e-02, 6.397e-03, -1.386e-04, 0.0),
    10: (0.0, -6.504e-02, 1.142e-02, 3.132e-03, -7.375e-04, 3.586e-05, 0.0),
    11: (-11.23, -6.758e-02, 2.173e-02, -6.288e-03, 1.014e-03, -8.117e-05, 2.424e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-5")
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
