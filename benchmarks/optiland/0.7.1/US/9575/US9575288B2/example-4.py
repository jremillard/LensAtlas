"""US9575288B2/example-4: miniature camera lens, 5 elements, 2.92 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.24
HALF_FIELD = 37.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.197, 0.401, (1.535, 56.16)),
    (-8.46, 0.027, None),
    (28.428, 0.23, (1.614, 25.58)),
    (1.813, 0.252, None),  # 5
    (4.921, 0.292, (1.535, 56.16)),
    (6.139, 0.294, None),
    (-15.081, 0.369, (1.535, 56.16)),
    (-1.16, 0.298, None),
    (-11.05, 0.309, (1.535, 56.16)),  # 10
    (1.13, 0.13, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.01087, -2.336e-02, -1.97e-01, 5.61e-01, -1.568e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.745e-01, -3.588e-01, -9.834e-01, 1.128e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.776e-01, 2.419e-01, -2.299e+00, 3.23e+00, 0.0, 0.0, 0.0),
    5: (4.75, -7.572e-02, 3.921e-01, -7.178e-01, 2.812e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.828e-01, 2.024e-01, 4.072e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.166e-01, 1.897e-01, -4.113e-01, 8.384e-01, -1.303e-01, 0.0, 0.0),
    8: (0.0, 1.127e-01, -2.63e-01, -2.28e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.333, -1.413e-03, 3.753e-01, -6.175e-01, 3.697e-01, -8.292e-02, 0.0, 0.0),
    10: (-89.29, -3.356e-01, 2.263e-01, -6.704e-02, 8.518e-03, 0.0, 0.0, 0.0),
    11: (-8.539, -2.221e-01, 1.508e-01, -7.817e-02, 2.247e-02, -3.382e-03, 1.395e-04, 2.177e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575288B2/example-4")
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
