"""Camera lens, 3 elements, 4.32 mm, f/4. Optiland 0.7.1.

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
    4: (-6.2121236, -0.1421075, 0.0492583, -0.001896358, -0.001048479, 1.270435e-05),
    5: (-0.6119161, -0.009013852, 0.009477626, 0.004045367, -0.0004583173, 1.708697e-05),
    6: (-8.1022434, -0.05224621, 0.02471356, -0.005362617, 0.0003412775, 1.368477e-05),
    7: (-4.9418225, -0.04667482, 0.01469927, -0.0028585, 0.0002157729, -2.586001e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (3.146, 1.0, 1.713),
    (12.111, 1.1, None),
    (-1.55, 1.1, 1.50914),
    (-1.345, 0.2, None),  # 5
    (2.182, 1.0, 1.50914),
    (1.45, 1.158, None),
    (INF, 0.5, 1.5168),
    (INF, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6992840B2/example-2")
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
