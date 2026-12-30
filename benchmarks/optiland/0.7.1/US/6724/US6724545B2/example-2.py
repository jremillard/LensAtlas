"""Camera lens of a single plastic piece with a Fresnel face, 3.2 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (22.86029, -0.04923784, 0.008434293, -0.03738623, -0.06523998),
    3: (-0.9991159, 0.0008548763, 0.0002344517, 4.159776e-06, 5.691857e-07),
    4: (-0.9971921, 0.0008783094, 0.000233998, 4.274579e-06, 5.700872e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0248, None),  # 1
    (4.324, 3.5629, 1.518),
    (-2.181, 0.0, 894.498),
    (-2.1808357, 1.0, None),
    (INF, 1.0, 1.5163),  # 5
    (INF, 0.6392, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6724545B2/example-2")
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
