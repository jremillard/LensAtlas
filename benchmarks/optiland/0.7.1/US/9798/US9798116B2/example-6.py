"""US9798116B2/example-6: miniature camera lens, 5 elements, 4.71 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.71 / 2.2
HALF_FIELD = 35.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (1.614, 0.628, (1.544, 55.57)),
    (12.591, 0.088, None),
    (4.535, 0.22, (1.635, 23.97)),
    (2.161, 0.599, None),  # 5
    (-6.796, 0.307, (1.544, 55.57)),
    (-2.857, 0.369, None),
    (-1.113, 0.277, (1.639, 23.23)),
    (-1.335, 0.389, None),
    (3.017, 0.948, (1.544, 55.57)),  # 10
    (1.951, 0.204, None),
    (INF, 0.322, (1.535, 55.66)),
    (INF, 0.115, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.729, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.239e-04, 1.929e-02, -2.631e-02, -2.527e-03, 3.072e-02, -1.692e-02, 0.0),
    3: (24.74, -5.801e-02, 5.65e-02, -1.45e-02, -8.675e-03, 1.08e-02, -8.963e-03, 0.0),
    4: (-50.29, -7.901e-02, 9.725e-02, 1.355e-02, -5.394e-02, 1.46e-02, 0.0, 0.0),
    5: (-8.615, 2.753e-02, 5.177e-02, 7.271e-02, -1.021e-01, 5.637e-02, -2.927e-03, 0.0),
    6: (0.0, -9.798e-02, -2.279e-02, 1.802e-02, 2.425e-02, -6.249e-03, 1.228e-02, -8.61e-03),
    7: (2.349, -2.487e-02, -4.689e-02, 5.196e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-4.092, -2.818e-02, -2.885e-03, 4.449e-02, -1.898e-02, -1.577e-03, 1.383e-03, 0.0),
    9: (-0.7796, 8.952e-02, -2.53e-02, 1.211e-02, 3.216e-03, -1.315e-03, -6.889e-04, 1.876e-04),
    10: (-26.27, -1.046e-01, 3.896e-02, -1.86e-02, 7.501e-03, -1.659e-03, 1.834e-04, -8.133e-06),
    11: (-9.941, -5.639e-02, 1.065e-02, -3.088e-03, 7.829e-04, -1.128e-04, 8.11e-06, -2.241e-07),
    12: (0.0, -7.612e-03, -1.015e-04, 4.157e-05, 1.265e-07, 0.0, 0.0, 0.0),
    13: (0.0, 6.29e-03, -1.65e-03, -2.549e-06, 5.363e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9798116B2/example-6")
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
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
