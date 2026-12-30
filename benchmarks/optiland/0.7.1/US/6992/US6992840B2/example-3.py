"""Camera lens, 3 elements, 4.35 mm, f/3.96. Optiland 0.7.1.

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
    4: (-1.670092, -0.112565, 0.123017, 0.015665, -0.0599665, 0.0196191),
    5: (-0.823412, -0.0246163, 0.0547524, 0.00893677, -0.00360461, -0.000262376),
    6: (-18.319785, -0.0952914, 0.0361838, -0.00535602, -7.28733e-05, 4.65912e-05),
    7: (-2.122651, -0.110829, 0.0245901, -0.00389719, 0.000412155, -2.68544e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (2.1, 1.032, 1.497),
    (-22.79, 0.821, None),
    (-1.318, 1.097, 1.50914),
    (-1.155, 0.1, None),  # 5
    (4.766, 1.0, 1.50914),
    (1.546, 0.769, None),
    (INF, 0.75, 1.5168),
    (INF, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992840B2/example-3")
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
