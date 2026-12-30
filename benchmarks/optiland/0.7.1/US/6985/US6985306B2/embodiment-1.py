"""Camera lens, 4 elements, 5.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-6.1445864, -0.03773895, 0.002167207, -0.0001712381, -3.739809e-06, 1.238883e-07),
    7: (-0.9787771, -0.01629791, -0.0002108944, 0.0001949735, -1.372312e-05, -3.778208e-07),
    8: (-14.401424, -0.005056292, -0.002657496, -0.0006058138, 2.292696e-06, 3.666578e-07),
    9: (-7.0183648, -0.0002321751, -0.003355581, -5.973249e-05, 1.220479e-05, 1.313222e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (INF, 0.2, None),
    (4.29, 1.5, 1.8061),
    (-3.548, 0.77, 1.80518),
    (19.226, 1.1, None),  # 5
    (-2.503, 1.25, 1.50914),
    (-2.293, 0.2, None),
    (3.547, 1.24, 1.50914),
    (3.85, 0.5, None),
    (INF, 1.0, 1.5168),  # 10
    (INF, 0.587, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985306B2/embodiment-1")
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
