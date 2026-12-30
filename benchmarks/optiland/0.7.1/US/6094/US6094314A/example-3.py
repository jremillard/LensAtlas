"""Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (46.4554, 6.309, 9.69),
    2: (25.1017, 8.124, 9.69),
    3: (13.2045, 10.347, 9.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.07941287, -8.808001e-08, -5.903164e-07, 3.804484e-09, -1.591253e-11),
    4: (17.11194, -0.001193943, -2.782196e-05, -1.155262e-06, -7.857594e-08),
    6: (62.45612, -1.736043e-08, -3.905838e-09, 2.548671e-10, 0.0),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (172.632162, 2.230566, 1.664459),  # 1
        (13.639534, d2, None),
        (INF, 1.660682, None),
        (-30.89272, 6.409483, 1.49241),
        (-6.140606, d5, None),  # 5
        (78481.837471, 0.0, 1001.0),
        (INF, 1.5, 1.49241),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094314A/example-3")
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
