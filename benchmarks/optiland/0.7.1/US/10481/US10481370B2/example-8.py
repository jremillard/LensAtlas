"""US10481370B2/example-8: camera lens, 7 elements, 1 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9223, 0.0632, (1.57957, 53.74)),  # 1
    (0.5749, 0.3992, None),
    (0.5513, 0.1062, (1.7725, 49.62)),
    (1.0806, 0.1583, None),
    (INF, 0.0928, None),  # 5: stop
    (0.7481, 0.1367, (1.883, 40.66)),
    (-0.7562, 0.0316, (1.69895, 30.13)),
    (0.9931, 0.0974, None),
    (-0.5135, 0.0368, (1.69895, 30.13)),
    (3.0398, 0.0635, (1.755, 52.33)),  # 10
    (-7.5617, 0.0105, None),
    (3.3409, 0.1196, (1.7905, 45.01)),
    (-0.8993, 0.675, None),
    (INF, 0.0963, (1.5168, 64.2)),
    (INF, 0.0774, None),  # 15
    (INF, 0.0368, (1.5168, 64.2)),
    (INF, 0.038, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.3016e+00, 3.4411e+00, 2.7592e+00, -4.1017e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10481370B2/example-8")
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
