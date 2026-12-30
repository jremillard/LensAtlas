"""Camera lens, 3 elements, 3.385 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0920969, -0.0614064, 0.118056, -0.704346),
    4: (-0.252467, 0.00838535, -0.118175, 0.131749, -0.0725158),
    5: (-3.095642, -0.8496, 0.825137, -0.294824, 0.0111783),
    6: (-3.231028, -0.197228, 0.0719297, 0.0320525, -0.0135981),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (INF, 0.03, None),
    (6.513, 1.45, 1.525),
    (-1.259, 0.923303, None),
    (-0.705, 0.69, 1.607),  # 5
    (-1.138, 0.200014, None),
    (INF, 0.55, 1.517),
    (INF, 1.044995, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7027234B2/embodiment-3")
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
