"""Camera lens, 6 elements, 1.26 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 9.1257393e-05, -0.00077836115, -0.00027070206, -6.9600813e-05, 2.054583e-05, 1.9019799e-06),
    4: (-1.0, -0.0013310763, 0.0040606486, 0.00083034812, 0.00046466358, -2.2646755e-05, -2.989841e-05),
    5: (-1.0, 0.00012157838, -0.00019606748, 0.00057509224, 0.0004967897, 0.0001346721, -5.774273e-05),
    6: (-1.0, -0.00061820599, 0.00021029239, 0.00022294058, 9.0450911e-05, 6.2226563e-05, -6.2468217e-06),
    12: (-1.0, -0.0050590132, -0.0020515757, 0.00015974456, 0.00032090727, 0.00014895527, -7.0816505e-06),
    13: (-1.0, -0.0015087804, 0.0044889384, 0.0010901659, 0.0001859138, 3.5366868e-05, 2.4235106e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.7039, 1.23161, 1.883),  # 1
    (4.8927, 3.64353, None),
    (-24.3483, 0.89999, 1.5339),
    (1.8993, 2.8158, None),
    (-670.4895, 2.57933, 1.614),  # 5
    (-5.5631, 1.15501, None),
    (INF, 0.39756, None),
    (4.8908, 3.15, 1.6228),
    (-4.8689, 0.58713, None),
    (-3.8315, 0.74999, 1.9229),  # 10
    (18.8948, 0.39375, None),
    (4.0281, 1.83749, 1.5339),
    (-3.1365, 0.75, None),
    (INF, 0.3, 1.5168),
    (INF, 2.1107, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019634B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
