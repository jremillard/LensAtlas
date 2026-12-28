"""US9535235B2/example-5: miniature camera lens, 5 elements, 3.04 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2
HALF_FIELD = 37.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.221, None),  # 1: stop
    (1.295, 0.478, (1.544, 55.57)),
    (-90.0, 0.042, None),
    (5.23, 0.185, (1.635, 23.97)),
    (1.78, 0.324, None),  # 5
    (INF, 0.434, (1.535, 56.16)),
    (INF, 0.257, None),
    (-3.94, 0.401, (1.544, 55.57)),
    (-0.746, 0.015, None),
    (2.581, 0.271, (1.535, 56.16)),  # 10
    (0.812, 0.323, None),
    (-2.1793, 0.202, (1.535, 56.16)),
    (-90.0, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.491, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.4, -9.533e-02, 7.999e-02, -9.243e-01, 1.047e+00, 1.092e+00, -3.108e+00),
    3: (0.0, -3.619e-01, 2.175e+00, -7.599e+00, 1.77e+01, -2.515e+01, 1.452e+01),
    4: (0.0, -6.459e-01, 3.721e+00, -1.167e+01, 2.44e+01, -3.311e+01, 1.974e+01),
    5: (-10.3, -1.236e-01, 1.676e+00, -3.984e+00, 6.095e+00, -7.168e+00, 4.51e+00),
    6: (0.0, -2.495e-01, 2.804e-01, -3.658e-01, 9.93e-01, -7.65e-01, 0.0),
    7: (0.0, -2.601e-01, 1.442e-01, -2.674e-01, 2.402e-01, 0.0, 0.0),
    8: (0.0, 4.933e-02, -1.711e-01, 2.357e-03, 8.243e-02, -5.936e-02, 0.0),
    9: (-5.504, -2.025e-01, 2.405e-01, -1.74e-01, 1.34e-01, -5.416e-02, 3.884e-03),
    10: (0.0, -4.168e-01, 1.262e-01, 1.634e-02, -1.045e-02, 2.257e-03, -9.585e-04),
    11: (-8.862, -2.11e-01, 1.105e-01, -4.262e-02, 1.179e-02, -2.696e-03, 3.113e-04),
    12: (0.0, 9.999e-02, -1.622e-02, -1.281e-04, 4.22e-04, 0.0, 0.0),
    13: (0.0, -3.193e-02, 2.491e-03, 1.423e-03, -3.129e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9535235B2/example-5")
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
