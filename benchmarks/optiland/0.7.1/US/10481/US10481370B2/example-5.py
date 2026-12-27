"""US10481370B2/example-5: camera lens, 7 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.9
HALF_FIELD = 38.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.6259, 0.0654, (1.57957, 53.74)),  # 1
    (0.5493, 0.3104, None),
    (0.6062, 0.1443, (1.7725, 49.62)),
    (1.5848, 0.1253, None),
    (INF, 0.0599, None),  # 5: stop
    (0.904, 0.1361, (1.883, 40.66)),
    (-0.7166, 0.049, (1.69895, 30.13)),
    (1.5976, 0.1116, None),
    (-0.5352, 0.0381, (1.69895, 30.13)),
    (2.4515, 0.1144, (1.755, 52.34)),  # 10
    (-1.3426, 0.0136, None),
    (-2.5596, 0.0899, (1.7905, 44.98)),
    (-0.8727, 0.7, None),
    (INF, 0.0512, (1.5168, 64.2)),
    (INF, 0.0708, None),  # 15
    (INF, 0.0381, (1.5168, 64.2)),
    (INF, 0.0812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.01556e+00, 3.4327e+00, 7.30966e+00, -2.79168e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10481370B2/example-5")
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
