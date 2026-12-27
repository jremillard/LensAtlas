"""US9638837B2/example-3: miniature camera lens, 5 elements, 2.93 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.93 / 2.44
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.112, 0.363, (1.544, 55.57)),
    (-8.037, 0.024, None),
    (8.252, 0.23, (1.635, 23.97)),
    (1.421, 0.215, None),  # 5
    (13.123, 0.289, (1.544, 55.57)),
    (-7.101, 0.26, None),
    (-1.79, 0.269, (1.544, 55.57)),
    (-1.948, 0.281, None),
    (1.467, 0.54, (1.535, 56.16)),  # 10
    (1.018, 0.19, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.528, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.82, 1.546e-01, -1.174e-01, 5.35e-01, -1.832e+00, 6.917e-01, 0.0, 0.0),
    3: (0.0, 3.502e-01, -8.411e-01, -1.449e-01, 1.278e+00, -1.288e+00, 0.0, 0.0),
    4: (-82.87, 2.954e-01, -3.481e-01, -9.16e-01, 1.563e+00, 1.43e+00, -1.485e+00, 0.0),
    5: (0.0, 4.459e-03, 5.797e-01, -9.623e-01, 1.035e+00, 5.311e-01, -8.18e-01, 0.0),
    6: (81.59, -2.059e-01, 3.044e-01, 2.54e-01, 8.77e-01, -1.413e+00, 1.076e+00, 0.0),
    7: (60.88, -2.05e-01, 8.499e-02, 1.632e-01, -4.477e-01, 7.227e-01, 1.384e+00, 0.0),
    8: (-0.4286, 1.616e-01, -7.691e-01, 6.166e-01, -4.091e-01, -2.883e-01, 3.314e-02, -9.256e-01),
    9: (1.163, 3.392e-02, 1.096e-01, -1.851e-01, 3.648e-02, 2.362e-02, 1.186e-02, -2.775e-02),
    10: (-13.56, -2.619e-01, 1.13e-01, -7.046e-03, -5.748e-03, -2.364e-03, 2.25e-04, 3.075e-04),
    11: (-5.698, -1.646e-01, 8.086e-02, -3.211e-02, 5.963e-03, -1.548e-05, -1.355e-04, -4.675e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638837B2/example-3")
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
