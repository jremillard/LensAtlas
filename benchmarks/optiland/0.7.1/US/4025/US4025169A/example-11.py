"""Camera lens, 12 elements, 1 mm, f/1.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    14: (-1.0, 0.028166962, -0.0075530319),
    19: (-1.0, 0.065533496, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.74796, 0.113696, 1.62299),  # 1
    (1.38529, 0.369517, None),
    (4.72779, 0.11305, 1.63282),
    (1.62153, 0.336512, None),
    (-9.7613, 0.251728, 1.70223),  # 5
    (-2.55659, 0.003873, None),
    (5.2478, 0.075885, 1.59282),
    (1.14502, 0.496877, None),
    (-1.08216, 0.108446, 1.73174),
    (-1.64005, 0.031053, None),  # 10
    (8.23292, 0.379461, 1.75711),
    (-1.87001, 0.176652, None),
    (1.56677, 0.465503, 1.744),
    (233.608, 0.079057, None),
    (6.15175, 0.156555, 1.71941),  # 15
    (1.70231, 0.59611, None),
    (-5.99853, 0.089333, 1.80518),
    (1.11299, 0.286056, 1.51009),
    (-27.8242, 0.003799, None),
    (5.38523, 0.167282, 1.7136),  # 20
    (-3.5453, 0.003731, None),
    (5.52585, 0.18979, 1.7873),
    (-2.37677, 1.38267, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-11")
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
out["bf"] = focus(lens)
print(json.dumps(out))
