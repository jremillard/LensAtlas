"""Camera lens, 5 elements, 39.6 to 73.3 mm, f/5.6 to 10.3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (17.25, 6.651865),
    2: (9.44, 23.344167),
    3: (3.8, 45.658883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-550790.0, -0.00012975, -2.8581e-07, 3.0098e-09, -6.8519e-12),
    4: (2.5669, 6.3834e-05, -8.1136e-07, 6.3021e-09, -6.3671e-11),
    7: (48.682, 5.6343e-05, 2.0704e-06, -3.5854e-08, 2.2264e-10),
    8: (239.07, -6.1612e-05, 2.7406e-06, -3.9821e-08, 1.9414e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1805.078, 3.0, 1.525),  # 1
        (-17.348, 1.0, None),
        (-22.352, 1.8, 1.583),
        (-5313.28, 2.94, None),
        (-28.21, 4.5, 1.62299),  # 5
        (-13.081, d6, None),
        (-72.83, 2.2, 1.525),
        (-73.738, 6.6, None),
        (-11.7, 2.0, 1.525),
        (-31.13, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
