"""Zoom viewfinder, angular magnification 0.49 to 1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (7.0003, 2.974, 2.0417),
    2: (3.4727, 2.5182, 5.1219),
    3: (0.8225, 0.896, 10.7127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-15.4152, 0.00094512, -5.6294e-05, 1.6416e-05, -1.1763e-06),
    3: (1.2543, -0.00099621, 6.95e-05, 3.6228e-06, -1.8403e-07),
    6: (-5.9055, -0.00048765, 5.9548e-05, -2.4749e-06, 6.7913e-08),
    7: (21.7318, -0.00013853, -3.8638e-05, 4.7901e-06, -1.4494e-07),
    11: (0.9975, -0.00020417, 1.0477e-05, -5.456e-07, 6.838e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-27.6496, 1.0566, 1.58423),  # 1
        (10.6271, d2, None),
        (10.6401, 1.3188, 1.49241),
        (61.9156, d4, None),
        (16.5339, 1.7582, 1.49241),  # 5
        (-11.8504, d6, None),
        (29.0315, 17.7254, 1.52542),
        (INF, 0.0, None),
        (966.4284, 25.1705, 1.52542),
        (-38.864, 0.4203, None),  # 10
        (11.3582, 2.2535, 1.52542),
        (682.0047, 18.0686, None),
        (INF, 0.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-12")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["fr"] = focal_length(build(table[8:12], first=9))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
