"""Super wide angle camera lens, 7 elements, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0415, -0.0072169, 0.0010529, -7.0513e-05),
    4: (0.0, 0.078424, -0.013731, 0.011514, -0.0022907),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.361, 0.634, 1.7725),  # 1
    (2.917, 1.94, None),
    (-7.296, 1.76, 1.49176),
    (3.887, 2.204, None),
    (-15.84, 1.436, 1.84666),  # 5
    (-3.45, 0.574, None),
    (INF, 1.338, None),
    (-29.92, 0.317, 1.84666),
    (2.549, 2.165, 1.51633),
    (-3.963, 0.035, None),  # 10
    (4.186, 0.317, 1.84666),
    (2.4, 1.76, 1.7725),
    (-8.712, 0.0, None),
    (INF, 0.422, 1.51633),
    (INF, 2.423, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861999A/embodiment-1")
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
