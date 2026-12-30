"""Camera lens, 3 elements, 4.35 mm, f/3.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-2.601355, -0.137308, 0.0960919, 0.0212247, -0.0422257, 0.0127642),
    5: (-0.599466, -0.0726779, 0.0658986, 0.00794791, -0.0048927, 0.000364561),
    6: (-3.811586, -0.135551, 0.048056, -0.00645932, -0.000163678, 5.90135e-05),
    7: (-1.386796, -0.125179, 0.0267731, -0.00408565, 0.000437659, -2.92016e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (2.1, 1.013, 1.497),
    (-31.041, 0.84, None),
    (-1.307, 1.09, 1.50914),
    (-1.415, 0.1, None),  # 5
    (2.62, 1.045, 1.50914),
    (1.573, 0.783, None),
    (INF, 0.75, 1.5168),
    (INF, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992840B2/example-1")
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
out["xp"] = None  # this program cannot calculate it
print(json.dumps(out))
