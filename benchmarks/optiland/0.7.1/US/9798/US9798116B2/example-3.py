"""US9798116B2/example-3: miniature camera lens, 5 elements, 4.15 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.276, None),  # 1: stop
    (1.718, 0.507, (1.544, 55.57)),
    (9.438, 0.133, None),
    (2.996, 0.22, (1.639, 23.23)),
    (1.801, 0.415, None),  # 5
    (-13.134, 0.372, (1.544, 55.57)),
    (-2.511, 0.02, None),
    (INF, 0.259, (1.535, 55.66)),
    (INF, 0.39, None),
    (-0.847, 0.364, (1.639, 23.23)),  # 10
    (-1.23, 0.024, None),
    (2.022, 1.236, (1.544, 55.57)),
    (1.955, 0.54, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.561, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.16e-03, 3.761e-02, -5.439e-02, -6.624e-03, 9.68e-02, -7.115e-02, 0.0),
    3: (15.32, -7.454e-02, 1.085e-01, -8.601e-02, -1.322e-02, 4.563e-02, -3.629e-02, 0.0),
    4: (-31.12, -1.356e-01, 1.092e-01, 1.417e-02, -1.441e-01, 4.376e-02, 2.283e-02, 0.0),
    5: (-10.38, -1.86e-02, 1.024e-02, 1.288e-01, -2.425e-01, 1.564e-01, -2.795e-02, 0.0),
    6: (0.0, -8.171e-02, -4.947e-02, 3.894e-02, -3.019e-03, 2.399e-02, 5.154e-02, -4.171e-02),
    7: (3.428, -2.431e-02, -5.037e-02, 2.458e-02, 4.834e-02, 4.622e-03, 6.046e-03, 0.0),
    8: (0.0, -3.669e-02, -2.386e-02, 7.154e-03, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.058e-02, 5.094e-04, -2.151e-04, 0.0, 0.0, 0.0, 0.0),
    10: (-4.363, -7.187e-02, -1.232e-02, 1.202e-01, -4.675e-02, -7.169e-03, 3.261e-03, 4.275e-04),
    11: (-0.7103, 1.087e-01, -3.615e-02, 2.303e-02, 9.586e-03, -3.12e-03, -2.651e-03, 7.816e-04),
    12: (-21.41, -1.162e-01, 6.629e-02, -4.189e-02, 2.108e-02, -5.88e-03, 8.242e-04, -4.621e-05),
    13: (-8.826, -4.764e-02, 1.807e-02, -7.454e-03, 2.165e-03, -3.877e-04, 3.801e-05, -1.548e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9798116B2/example-3")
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
