"""Camera lens, 2 elements, 3.792 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1212, -0.02155, 0.0333, -0.0447, 0.01366),
    2: (3.1, -0.1115, 0.7037, -0.867, -1.43),
    5: (7.55, -0.07, 0.277, -2.1, 2.0),
    6: (1.3, 0.0197, -0.16, 0.214, -0.125),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0807, 1.1, 1.583),  # 1
    (1.2496, 0.15, None),
    (INF, 0.05, None),
    (INF, 0.15, None),
    (-1.9498, 0.95, 1.583),  # 5
    (-1.6027, 0.5091, None),
    (INF, 0.5, 1.49),
    (INF, 1.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888686B2/embodiment-7")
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
print(json.dumps(out))
