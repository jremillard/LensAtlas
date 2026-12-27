"""US9915803B2/example-1: camera lens, 7 elements, 1 mm, f/2.88. Optiland 0.7.1.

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
    (2.4315, 0.0654, (1.57957, 53.74)),  # 1
    (0.5622, 0.4212, None),
    (0.6232, 0.1563, (1.7725, 49.62)),
    (1.3691, 0.1253, None),
    (INF, 0.0641, None),  # 5: stop
    (0.935, 0.1303, (1.883, 40.66)),
    (-0.7187, 0.0327, (1.69895, 30.13)),
    (1.7751, 0.1252, None),
    (-0.5804, 0.0381, (1.69895, 30.13)),
    (2.0786, 0.1106, (1.755, 52.33)),  # 10
    (-1.3257, 0.0109, None),
    (-2.1853, 0.0817, (1.7905, 45.01)),
    (-0.9637, 0.7219, None),
    (INF, 0.0997, (1.5168, 64.2)),
    (INF, 0.0801, None),  # 15
    (INF, 0.0381, (1.5168, 64.2)),
    (INF, 0.0381, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.0347e+00, 3.05e+00, 6.072e+00, -3.0169e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9915803B2/example-1")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
