"""Camera lens, 4 elements, 3.3 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00019223, 1.08217e-05, -5.42384e-07, 1.81628e-08),
    7: (0.0, -0.00566954, -0.000908743, -6.77044e-05, 0.0),
    8: (0.0, -0.00157055, -0.000992291, 0.0001497, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.594, 1.0, 1.492),  # 1
    (3.047, 5.0, None),
    (INF, 1.7, 1.492),
    (INF, 4.3, None),
    (3.521, 2.5, 1.497),  # 5
    (-9.754, 0.2, None),
    (6.935, 1.5, 1.492),
    (-8.222, 0.3, None),
    (-4.826, 1.0, 1.84666),
    (113.237, 1.0, None),  # 10
    (INF, 0.8, 1.51633),
    (INF, 2.815713, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-11")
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
