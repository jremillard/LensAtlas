"""Wide-angle lens, 6 elements, f = 1, f/2.2, half field 31.3 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.9913748, -5.523954e-05, -4.624334e-09, -1.71362e-11, -8.91881e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.0451, 0.09854, 1.7725),  # 1
    (0.6894, 0.58741, None),
    (1.1719, 0.28196, 1.83481),
    (-2.2171, 0.14077, None),
    (INF, 0.42231, None),  # 5
    (-0.6325, 0.08446, 1.84666),
    (2.6782, 0.01817, None),
    (18.4904, 0.22391, 1.7725),
    (-0.9993, 0.02815, None),
    (-9.4929, 0.26319, 1.713),  # 10
    (-1.1394, 0.15937, None),
    (1.6356, 0.26519, 1.49018),
    (INF, 0.1, None),
    (INF, 0.42347, 1.51633),
    (INF, 0.53757, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353509B1/embodiment-2")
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
