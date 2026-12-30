"""Camera lens, 7 elements, 28.8 mm, f/2.89. Optiland 0.7.1.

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

POSITIONS = {  # d12
    1: (19.56999,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6157, -1.981e-05, -1.4141e-06, 4.4671e-08, -6.2712e-10),
    11: (0.8971, -5.8969e-05, 3.4204e-06, -1.2977e-07, 1.8051e-09),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-26.372, 0.9, 1.68682),  # 1
        (36.978, 0.1, None),
        (12.359, 3.39, 1.82907),
        (-12.344, 0.8, 1.75273),
        (-44.069, 0.8, None),  # 5
        (INF, 2.15, None),
        (-11.067, 0.8, 1.54331),
        (30.398, 4.28, 1.834),
        (-7.748, 0.8, 1.74512),
        (-19.873, 1.89, None),  # 10
        (-9.934, 1.0, 1.62765),
        (-16.185, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
