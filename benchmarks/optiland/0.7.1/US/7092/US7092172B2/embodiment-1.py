"""Miniature camera lens, 4 elements, 4.6 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.075798, 0.0068323, 0.0070011, 0.0, 0.0),
    2: (16.269, -0.044165, -0.051535, -0.13163, -0.0046932),
    4: (-0.78922, -0.10535, -0.0046823, 0.046585, -0.99136),
    5: (-1.4014, -0.0005839, 0.018702, 0.0, 0.0),
    6: (16.053, 0.00013798, -0.025576, 0.016382, -0.0031037),
    7: (-4.9016, -0.0304, 0.0017725, 0.0, 0.0),
    8: (-3.5486e+19, 0.012022, -0.00070126, 0.0, 0.0),
    9: (-593180000.0, 0.0033798, -0.00073468, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.33, 0.98, 1.5091),  # 1
    (3.3, 0.12, None),
    (INF, 0.53, None),
    (-0.9, 0.5, 1.5839),
    (-1.23, 0.05, None),  # 5
    (-10.36, 0.98, 1.5091),
    (-4.45, 0.05, None),
    (500.0, 2.64, 1.5091),
    (-9.84, 0.6, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092172B2/embodiment-1")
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
