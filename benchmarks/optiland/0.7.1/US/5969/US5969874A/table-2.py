"""Long projection lens for a liquid crystal or mirror panel, 514-515 mm, F/5.75, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d11
    1: (3406.72, 23.039, 317.28),
    2: (5864.56, 18.696, 272.413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.0991e-08, 2.0041e-12, -1.9651e-16, -4.5534e-20, -2.6881e-24, 1.0855e-27),
    2: (0.0, 1.3196e-09, 1.6297e-11, -3.5632e-15, 4.6548e-19, -2.9665e-23, 2.1789e-27),
    4: (0.0, -4.6012e-08, -6.3344e-12, 1.4385e-15, -8.897e-20, -3.9446e-23, 4.4942e-27),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (126.8687, 33.0, 1.49354),  # 1
        (548.1152, 20.29232, None),
        (-369.9293, 13.2, 1.59495),
        (233.1603, d4, None),
        (184.6235, 27.5, 1.51872),  # 5
        (-279.5319, 63.63133, None),
        (INF, 45.11486, None),
        (-78.9788, 5.5, 1.64128),
        (-396.7956, 0.55, None),
        (4927.7431, 11.0, 1.62408),  # 10
        (-210.3431, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969874A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
