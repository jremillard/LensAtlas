"""Camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.3732, -0.09682, 0.3722, -1.991, 2.404, 0.0),
    4: (10.97, 0.1206, -0.5657, 2.056, -0.3087, 0.0),
    5: (15.87, 0.02494, -1.244, 1.218, 6.707, -24.23),
    8: (30.0, -0.4035, 0.2869, -0.02112, -0.05881, 0.005251),
    9: (-0.7954, -0.614, 0.3366, -0.00698, -0.05178, 0.01279),
    12: (-2.468, -0.2468, 0.09872, -0.03893, 0.01152, -0.001375),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.82, 0.233, 1.52),  # 1
    (INF, 0.3, 1.474),
    (INF, 0.05, 1.55),
    (2.017, 0.369, None),
    (-2.302, 0.113, 1.55),  # 5
    (INF, 0.3, 1.474),
    (INF, 0.25, 1.52),
    (-324.731, 0.151, None),
    (1.397, 0.25, 1.52),
    (INF, 0.3, 1.474),  # 10
    (INF, 0.114, 1.52),
    (1.377, 0.369, None),
    (INF, 0.3, 1.516),
    (INF, 0.077, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-35")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
