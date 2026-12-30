"""Phone camera lens, 4 elements, 4.6 mm, f/2.8, embodiment 2. Optiland 0.7.1.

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
    4: (0.78076, -0.021697, 0.027786, -0.0039258),
    7: (-3.0607, -0.041942, 0.010402, 0.0),
    9: (-8.0802, -0.0073101, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.78, 0.78, 1.7433),  # 1
    (25.69, 0.11, None),
    (INF, 0.98, None),
    (-2.77, 0.6, 1.5839),
    (-13.16, 0.08, None),  # 5
    (-19.41, 1.5, 1.5091),
    (-1.05, 0.1, None),
    (10.28, 0.8, 1.5839),
    (1.43, 0.56, None),
    (INF, 1.5, None),  # 10
    (INF, 0.003789758, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6950246B2/embodiment-2")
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
