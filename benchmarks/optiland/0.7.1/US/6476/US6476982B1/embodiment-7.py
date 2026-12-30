"""Camera lens, 4 elements, 5.52 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-37.6833, -0.0458409, 0.0074123, 0.0, 0.0),
    5: (-16.8226, -0.0527385, 0.00710354, 0.00213133, 7.4654e-05),
    6: (3.16915, -0.0683856, 0.00512184, -0.000110503, -0.000156553),
    7: (-20.01, -0.00758354, -0.00461183, 0.000955984, -8.76261e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.003, 1.26, 1.7725),  # 1
    (-6.899, 0.5, 1.69895),
    (4.953, 0.98, None),
    (-3.378, 0.81, 1.49241),
    (-2.5, 0.14, None),  # 5
    (4.273, 1.0, 1.49241),
    (2.82, 0.61, None),
    (INF, 0.5, 1.5168),
    (INF, 0.996812, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476982B1/embodiment-7")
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[6:-1])
print(json.dumps(out))
