"""Camera lens, 4 elements, 5.58 mm, f/2.85. Optiland 0.7.1.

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
    5: (-3.24766, -0.0154545, 0.00749114, -0.000779269, 8.9513e-05),
    6: (-19.8308, -0.0113152, 0.0033019, -0.000427202, 1.20958e-05),
    7: (-0.738649, -0.0294761, 0.00333723, -0.000243027, 2.66214e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.704, 1.27, 1.835),  # 1
    (-3.704, 0.67, 1.74077),
    (5.187, 0.92, None),
    (-4.425, 1.12, 1.49241),
    (-2.602, 0.03, None),  # 5
    (5.273, 1.39, 1.49241),
    (3.315, 0.6, None),
    (INF, 0.5, 1.5168),
    (INF, 1.00599, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476982B1/embodiment-9")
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
