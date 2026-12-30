"""Phone camera lens, 4 elements, 4.6 mm, f/2.8, embodiment 1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.58166, -0.029072, 0.032484, -0.0038009),
    7: (-2.9953, -0.047166, 0.010868, 0.0),
    9: (-7.6191, -0.0067292, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.95, 0.87, 1.5091),  # 1
    (233.13, 0.1, None),
    (INF, 1.0, None),
    (-2.27, 0.6, 1.5839),
    (-4.14, 0.1, None),  # 5
    (-5.47, 1.41, 1.5091),
    (-0.97, 0.1, None),
    (9.2, 0.7, 1.5839),
    (1.31, 0.63, None),
    (INF, 1.5, None),  # 10
    (INF, -0.02047937, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6950246B2/embodiment-1")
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
out["image"] = focus(lens)
print(json.dumps(out))
