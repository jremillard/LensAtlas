"""US9575288B2/example-6: miniature camera lens, 5 elements, 2.95 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.95 / 2.04
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.198, None),  # 1: stop
    (1.266, 0.521, (1.544, 55.57)),
    (-3.863, 0.017, None),
    (7.385, 0.19, (1.635, 23.97)),
    (1.287, 0.321, None),  # 5
    (6.63, 0.407, (1.535, 56.16)),
    (6.572, 0.217, None),
    (-4.918, 0.473, (1.535, 56.16)),
    (-0.73, 0.13, None),
    (-7.855, 0.383, (1.535, 56.16)),  # 10
    (0.862, 0.264, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.488, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.687, 2.313e-01, -2.649e-01, 5.908e-01, -7.179e-01, 0.0, 0.0, 0.0),
    3: (0.0, 3.459e-01, -3.524e-01, -6.876e-01, 6.755e-01, 0.0, 0.0, 0.0),
    4: (0.0, 3.157e-02, 7.744e-01, -2.919e+00, 2.589e+00, -6.191e-02, 0.0, 0.0),
    5: (-4.153, -8.522e-02, 1.202e+00, -2.339e+00, 1.767e+00, 1.229e-01, 0.0, 0.0),
    6: (0.0, -2.708e-01, 1.461e-01, 1.127e-01, -7.602e-02, 1.184e-01, 0.0, 0.0),
    7: (0.0, -1.942e-01, -6.385e-02, -1.099e-01, -4.048e-02, 2.1e-01, 0.0, 0.0),
    8: (0.0, 1.043e-01, -1.651e-01, 4.116e-02, -3.319e-01, 2.415e-01, 0.0, 0.0),
    9: (-4.565, -2.657e-01, 6.398e-01, -7.263e-01, 4.704e-01, -1.497e-01, 1.482e-02, 8.389e-04),
    10: (0.0, -2.677e-01, 1.515e-01, -5.736e-03, -9.097e-03, -1.485e-03, 1.584e-03, -2.29e-04),
    11: (-8.364, -2.259e-01, 1.642e-01, -9e-02, 2.871e-02, -4.727e-03, 1.952e-04, 3.103e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575288B2/example-6")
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
