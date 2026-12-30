"""Camera lens, 4 elements, 4.69 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (4.4604, -0.010893, 0.0079089),
    2: (-1435.0, -0.0029077, 0.0177),
    4: (0.063974, 0.018395, -0.0056187),
    5: (0.0, -0.01396, -0.0079821),
    6: (-0.83668, 0.16135, 0.00072167),
    7: (-0.98826, 0.044331, 0.0099636),
    8: (-8.4882, 0.0038781, -0.00055494),
    9: (-186170000000.0, 0.0097735, -0.0012384),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.16, 0.5, 1.5839),  # 1
    (-18.96, 0.05, None),
    (INF, 0.05, None),
    (2.69, 1.15, 1.5891),
    (-5.73, 1.47, None),  # 5
    (-0.64, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (2.85, 1.73, 1.5256),
    (96.57, 1.51, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095570B2/embodiment-3")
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
