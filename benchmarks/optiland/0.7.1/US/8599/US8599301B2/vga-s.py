"""Wide camera lens on one glass wafer, 0.98 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    2: (1.438326, -0.1275, -0.9764, 0.8386, -21.14),
    6: (-1.367766, 2.33, -6.933, 19.49, -20.96),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.04867617, None),  # 1
    (0.7244954, 0.05659412, 1.481),
    (INF, 0.0, 1.481),
    (INF, 0.7, 1.525),
    (INF, 0.1439282, 1.481),  # 5
    (-0.1636462, 0.296058, None),
    (INF, 0.4, 1.525),
    (INF, 0.04, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/vga-s")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
