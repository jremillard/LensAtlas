"""Miniature camera lens, 3 elements, 6.3 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.017716, -0.0062865, 0.00038626, 0.0),
    2: (0.0, 0.00050528, -0.0037597, 0.0, 0.0),
    4: (0.0, -0.025028, 0.0028395, -0.00082932, -0.00014358),
    5: (0.0, -0.0060209, 0.0002356, -1.0452e-05, 0.0),
    6: (0.0, 0.00013621, -0.00051099, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.433, 1.33, 1.691),  # 1
    (-2.974, 0.1, None),
    (5.66, 1.23, 1.83291),
    (2.056, 1.99, None),
    (4.664, 2.17, 1.52538),  # 5
    (10.163, 0.67, None),
    (INF, 0.5, 1.51633),
    (INF, 0.308954, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7307799B2/embodiment-3")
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
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[5:-1])
print(json.dumps(out))
