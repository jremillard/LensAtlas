"""Strong magnifying loupe of three plastic lenses, 14x, table III. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.771, 2.83861e-05, 2.21348e-08, 1.83601e-11, 1.4648e-14, 2.34678e-17),
    5: (-2.109, 0.000135741, -2.73921e-06, 5.13327e-08, -5.53944e-10, 2.48168e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 19.0, None),  # 1
    (54.801, 5.708, 1.491),
    (-12.117, 0.27, None),
    (12.697, 10.129, 1.491),
    (-4.457, 1.397, 1.59),  # 5
    (8.951, 5.48, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4094585A/table-3")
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
