"""Document scanner lens of 4 elements, 41.00 mm, f/4.40, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1e-06  # of the object

POSITIONS = {  # d10
    1: (3.710142,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 5.33596e-05, -4.97559e-09, -3.08944e-10, 2.95608e-12),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 431.85, None),
        (19.958, 2.24, 1.7433),
        (75.7, 2.09, None),
        (-32.834, 4.95, 1.68893),  # 5
        (22.884, 1.52, None),
        (49.445, 3.19, 1.8042),
        (-26.788, 36.82, None),
        (-16.135, 1.0, 1.53046),
        (-36.377, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
