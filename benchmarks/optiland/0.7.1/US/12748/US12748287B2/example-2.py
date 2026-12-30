"""Camera lens, 6 elements, 11.68 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-40.7674, 0.00110868, -1.90651e-05, 1.38389e-07, -1.18466e-09),
    2: (21.7417, 0.00038118, 4.64102e-05, -2.02203e-06, 1.32034e-08),
    3: (0.107001, -0.00261288, 0.000136038, -5.27034e-06, 0.0),
    4: (2.73336, -0.000114573, -1.63469e-05, -7.06508e-08, -6.10615e-08),
    7: (-12.477, 0.000715943, -8.23917e-05, 3.84937e-06, -2.57148e-07),
    8: (-87.9701, -0.00152391, 1.01237e-05, 1.40286e-06, -1.7928e-07),
    9: (-3.02436, -0.00394589, 0.000527906, -2.12493e-05, 2.95316e-07),
    10: (-2.18585, 0.000668795, 6.56385e-05, -1.36724e-06, -5.1707e-09),
    11: (0.0, 0.000611865, -8.35283e-06, -1.53958e-06, 2.81612e-08),
    12: (0.0, 0.000963174, 5.81917e-05, -3.34797e-06, 4.91582e-08),
    13: (-2.13272, -0.000380277, -4.28269e-05, 1.06757e-06, -7.47656e-09),
    14: (-1.59044, -0.00196264, 2.17006e-05, -1.48671e-08, -9.59665e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.52, 0.9, 1.53504),  # 1
    (30.268, 0.59, None),
    (5.062, 0.8, 1.5665),
    (8.515, 3.14, None),
    (INF, 1.67, None),  # 5
    (INF, 1.44, None),
    (11.016, 2.59, 1.53504),
    (-21.069, 2.64, None),
    (-3.021, 0.9, 1.6707),
    (-5.202, 0.25, None),  # 10
    (88.777, 2.86, 1.53504),
    (-7.238, 0.3, None),
    (3.574, 1.5, 1.53504),
    (3.13, 5.9, None),
    (INF, 1.0, 1.51633),  # 15
    (INF, 1.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12748287B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[13:-1])
print(json.dumps(out))
