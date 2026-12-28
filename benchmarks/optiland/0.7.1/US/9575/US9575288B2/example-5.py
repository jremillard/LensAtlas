"""US9575288B2/example-5: miniature camera lens, 5 elements, 2.95 mm, f/2.04. Optiland 0.7.1.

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
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.198, None),  # 1: stop
    (1.266, 0.513, (1.544, 55.57)),
    (-5.235, 0.017, None),
    (5.111, 0.189, (1.635, 23.97)),
    (1.287, 0.371, None),  # 5
    (8.291, 0.399, (1.535, 56.16)),
    (8.332, 0.227, None),
    (-8.13, 0.467, (1.535, 56.16)),
    (-0.817, 0.203, None),
    (-4.335, 0.363, (1.535, 56.16)),  # 10
    (0.999, 0.264, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.766, 3.077e-01, -3.604e-01, 7.02e-01, -6.805e-01, 0.0, 0.0, 0.0),
    3: (0.0, 2.12e-01, 9.292e-02, -1.164e+00, 7.97e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.247e-01, 1.205e+00, -3.654e+00, 3.456e+00, -8.493e-01, 0.0, 0.0),
    5: (-3.865, -1.053e-01, 1.152e+00, -2.272e+00, 1.855e+00, -8.304e-02, 0.0, 0.0),
    6: (0.0, -2.276e-01, 1.696e-02, 2.506e-01, -8.564e-02, 3.639e-02, 0.0, 0.0),
    7: (0.0, -1.585e-01, -2.513e-01, 2.119e-01, -2.105e-01, 2.179e-01, 0.0, 0.0),
    8: (0.0, 1.2e-01, -2.118e-01, 1.093e-04, -1.294e-01, 1.124e-01, 0.0, 0.0),
    9: (-4.749, -1.936e-01, 5.604e-01, -7.042e-01, 4.667e-01, -1.549e-01, 2.334e-02, -1.801e-03),
    10: (0.0, -2.104e-01, 1.199e-01, 2.532e-03, -8.049e-03, -2.687e-03, 1.784e-03, -2.29e-04),
    11: (-8.946, -2.074e-01, 1.533e-01, -8.42e-02, 2.721e-02, -5.023e-03, 4.796e-04, -1.507e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575288B2/example-5")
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
