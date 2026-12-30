"""Camera lens, 7 elements, 35 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.695e-05, -1.509e-08, -9.397e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (117.241, 1.5, 1.51823),  # 1
    (18.857, 15.822, None),
    (29.73, 8.5, 1.7725),
    (-28.916, 1.5, 1.59551),
    (1117.957, 6.566, None),  # 5
    (INF, 7.391, None),
    (-17.377, 1.5, 1.72825),
    (103.884, 5.007, 1.7725),
    (-21.608, 0.1, None),
    (-111.801, 0.1, 1.51742),  # 10
    (-111.801, 2.436, 1.804),
    (-44.086, 37.577724, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6384987B1/embodiment-2")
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
