"""Zoom viewfinder, angular magnification 0.5 to 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.0306, 0.595),
    2: (2.6881, 3.098),
    3: (1.5559, 5.2928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0081, -0.00088949, -1.756e-05, 8.427e-07, 3.0843e-08),
    4: (0.0206, 0.00090246, -2.4544e-05, 1.9954e-06, 1.1109e-08),
    5: (-0.003, -3.8983e-05, -0.00015155, 3.1156e-05, -1.8414e-06),
    6: (0.1229, 0.00040291, -0.0001848, 4.6486e-05, -2.8042e-06),
    12: (-2.0399, -4.3814e-05, -1.282e-06, 8.9292e-08, -1.7535e-09),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-7.7327, 1.0, 1.58423),  # 1
        (12.977, d2, None),
        (6.0114, 3.3714, 1.52542),
        (-7.1354, d4, None),
        (18.6067, 1.1307, 1.58423),  # 5
        (13.2363, 1.0195, None),
        (INF, 12.0, 1.52542),
        (INF, 2.1309, None),
        (INF, -0.1, None),
        (8.9743, 20.4021, 1.52542),  # 10
        (INF, 1.2184, None),
        (14.0632, 2.7568, 1.49241),
        (-15.8663, 15.92, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-6")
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
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
