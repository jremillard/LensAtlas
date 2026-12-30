"""Camera lens, 13 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    22: (-1.0, 0.1045481, -0.003482251),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.222, 0.188, 1.623),  # 1
    (1.723, 0.788, None),
    (3.316, 0.122, 1.691),
    (1.592, 0.706, None),
    (12.37, 0.311, 1.785),  # 5
    (-10.26, 0.061, None),
    (2.505, 0.093, 1.713),
    (1.32, 0.502, None),
    (3.437, 0.751, 1.713),
    (-1.32, 0.263, 1.548),  # 10
    (-3.998, 0.007, None),
    (1.349, 0.047, 1.788),
    (0.507, 0.231, None),
    (1.76, 0.383, 1.785),
    (-6.958, 0.056, None),  # 15
    (INF, 0.052, 1.522),
    (INF, 0.043, None),
    (-16.74, 0.176, 1.465),
    (-0.706, 0.115, None),
    (-1.339, 0.469, 1.785),  # 20
    (2.469, 0.001, 1.51),
    (2.701, 0.068, None),
    (-3.487, 0.142, 1.465),
    (-0.87, 0.003, None),
    (-4.205, 0.165, 1.465),  # 25
    (-1.049, 2.334, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3864026A/example-4")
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
