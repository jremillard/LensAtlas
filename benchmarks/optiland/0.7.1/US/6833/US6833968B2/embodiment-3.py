"""Camera lens, 2 elements, 3.912 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (34.85, -0.04651, 0.0214, -0.09504, 0.05164),
    3: (-0.05254, -0.01206, 0.008422, -0.003085, -0.0009854),
    6: (0.1914, -0.03215, 0.007814, -0.003069, 0.0001297),
    7: (-0.4005, 0.007101, -0.04901, 0.03515, -0.009398),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.085, None),  # 1
    (-10.1892, 1.6, 1.53),
    (-1.7455, 0.0, None),
    (INF, 0.05, None),
    (INF, 0.25, None),  # 5
    (2.2687, 0.78, 1.53),
    (1.5926, 1.1306, None),
    (INF, 1.05, 1.52),
    (INF, 1.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833968B2/embodiment-3")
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
print(json.dumps(out))
