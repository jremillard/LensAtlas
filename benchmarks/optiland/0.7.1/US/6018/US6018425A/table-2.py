"""Wide-angle lens, 2 elements, 1.1398 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.003913852, 6.16809e-05, -3.20782e-06),
    3: (0.0, -0.0379525, -0.0462606, 0.00962347),
    4: (0.0, 0.0557427, 0.0185043, 0.0320782),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-17.10151, 0.5262, 1.5264),  # 1
    (1.5786, 2.981802, None),
    (1.55668, 1.512826, 1.5264),
    (-1.74523, 0.4385, None),
    (INF, 0.3508, 1.51712),  # 5
    (INF, 1.342667, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6018425A/table-2")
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
