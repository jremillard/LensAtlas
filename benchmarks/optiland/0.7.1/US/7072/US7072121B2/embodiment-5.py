"""Zoom lens, 3 elements, 2.13 to 4.2619 mm, f/2.89 to 4.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (2.924, 0.617, 0.347, 0.884658),
    2: (1.922, 0.677, 1.044, 0.884658),
    3: (1.4, 0.749, 1.684, 0.884658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0280418, 0.0224581, -0.00583664, 0.000706179),
    2: (0.0, -0.057311, 0.0337406, -0.0284091, 0.0143394),
    3: (-0.334581, -0.0431923, -0.0145271, -0.00548452, -0.0488089),
    4: (2.070253, -0.0435529, 0.0478084, -0.0903417, 0.0280999),
    5: (0.0, -0.487796, 0.449262, -0.979384, 1.06765),
    6: (0.0, -0.380638, 0.600693, -0.745534, 0.683815),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (7.809, 0.47, 1.5247),  # 1
        (1.204, d2, None),
        (1.354, 1.0, 1.5247),
        (-2.63, d4, None),
        (9.92, 0.4, 1.607),  # 5
        (1.666, d6, None),
        (INF, 0.55, 1.517),
        (INF, 0.4, None),
        (INF, 0.4, 1.517),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072121B2/embodiment-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
