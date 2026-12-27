"""US9195031B2/example-6: miniature camera lens, 5 elements, 3.42 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.42 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.185, None),  # 1: stop
    (1.433, 0.526, (1.544, 55.57)),
    (9.744, 0.05, None),
    (14.565, 0.227, (1.635, 23.97)),
    (3.073, 0.332, None),  # 5
    (4.776, 0.342, (1.544, 55.57)),
    (4.75, 0.314, None),
    (-3.361, 0.542, (1.544, 55.57)),
    (-0.824, 0.217, None),
    (-17.345, 0.395, (1.535, 56.16)),  # 10
    (1.021, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.778, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1884, -1.983e-02, 3.925e-02, -1.824e-01, 1.898e-02, 4.155e-01, -5.683e-01),
    3: (0.0, -3.297e-01, 1.139e+00, -3.671e+00, 6.682e+00, -6.713e+00, 2.721e+00),
    4: (0.0, -3.758e-01, 1.574e+00, -4.267e+00, 7.08e+00, -6.724e+00, 2.842e+00),
    5: (-2.54, -1.109e-01, 7.317e-01, -1.313e+00, 1.65e+00, -1.373e+00, 6.327e-01),
    6: (0.0, -2.313e-01, 4.753e-02, -1.595e-02, 4.694e-03, 5.659e-02, -7.73e-02),
    7: (0.0, -1.435e-01, -8.709e-03, -1.635e-01, 3.419e-01, -3.612e-01, 1.424e-01),
    8: (0.0, 1.494e-02, 3.304e-02, -7.027e-02, -6.856e-04, 0.0, 0.0),
    9: (-3.482, -1.297e-01, 1.068e-01, -3.537e-03, -9.146e-03, -2.653e-03, 1.297e-03),
    10: (0.0, -1.157e-01, 2.83e-02, 6.151e-03, -3.397e-03, 4.998e-04, -2.479e-05),
    11: (-7.586, -1.091e-01, 4.675e-02, -1.59e-02, 3.329e-03, -4.084e-04, 2.282e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9195031B2/example-6")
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
