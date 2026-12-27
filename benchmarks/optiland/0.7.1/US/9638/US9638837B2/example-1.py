"""US9638837B2/example-1: miniature camera lens, 5 elements, 2.94 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.45
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.112, 0.38, (1.544, 55.57)),
    (-8.04, 0.024, None),
    (8.036, 0.23, (1.635, 23.97)),
    (1.399, 0.226, None),  # 5
    (9.949, 0.275, (1.544, 55.57)),
    (-7.04, 0.255, None),
    (-1.778, 0.253, (1.544, 55.57)),
    (-1.934, 0.293, None),
    (1.564, 0.54, (1.535, 56.16)),  # 10
    (1.03, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.815, 1.548e-01, -1.182e-01, 5.371e-01, -1.807e+00, 8.084e-01, 0.0, 0.0),
    3: (0.0, 3.507e-01, -8.403e-01, -1.443e-01, 1.266e+00, -1.358e+00, 0.0, 0.0),
    4: (-88.67, 2.943e-01, -3.518e-01, -9.307e-01, 1.522e+00, 1.342e+00, -1.593e+00, 0.0),
    5: (0.0, 4.286e-03, 5.713e-01, -9.793e-01, 1.034e+00, 5.561e-01, -1.14e+00, 0.0),
    6: (84.1, -2.086e-01, 3.009e-01, 2.408e-01, 8.371e-01, -1.491e+00, 1.031e+00, 0.0),
    7: (61.64, -2.05e-01, 8.095e-02, 1.647e-01, -4.38e-01, 7.269e-01, 1.334e+00, 0.0),
    8: (-0.5156, 1.611e-01, -7.54e-01, 6.123e-01, -4.285e-01, -2.989e-01, 6.738e-02, -7.831e-01),
    9: (1.065, 3.864e-02, 1.115e-01, -1.838e-01, 3.678e-02, 2.443e-02, 1.425e-02, -2.402e-02),
    10: (-17.72, -2.691e-01, 1.118e-01, -6.772e-03, -5.525e-03, -2.248e-03, 2.855e-04, 3.445e-04),
    11: (-6.093, -1.678e-01, 8.017e-02, -3.22e-02, 5.922e-03, -3.741e-05, -1.374e-04, 1.76e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638837B2/example-1")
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
