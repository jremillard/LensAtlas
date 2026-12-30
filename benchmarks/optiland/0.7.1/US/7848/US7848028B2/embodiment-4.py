"""Zoom lens, 13 elements, 1 to 28.171 mm, f/2.87 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d15, d17, d20, d23, d25
    1: (0.148, 10.962, 0.359, 0.317, 3.384, 0.356, 2.09, 0.117854),
    2: (5.436, 2.949, 1.317, 1.734, 1.967, 1.36, 2.515, 0.117458),
    3: (9.256, 0.75, 0.839, 2.797, 0.904, 1.849, 3.076, 0.117015),
    4: (10.736, 0.396, 0.485, 3.151, 0.55, 3.788, 1.503, 0.109081),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.0, -0.00743296, -0.000286011, -6.02466e-05, 1.66653e-05),
    17: (0.0, -0.004058, 0.00110574, -0.00106782, 0.0),
    21: (-2.426127, 0.00452525, 0.00100273, -0.000763468, 0.000174763),
}  # fmt: skip


def rows(d5, d11, d12, d15, d17, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (18.6536, 0.277, 1.90366),  # 1
        (9.8484, 0.927, 1.497),
        (-54.3931, 0.04, None),
        (8.5725, 0.641, 1.603),
        (27.6416, d5, None),  # 5
        (13.5989, 0.139, 1.883),
        (2.0326, 1.044, None),
        (-7.8501, 0.119, 1.7725),
        (6.8087, 0.023, None),
        (3.752, 0.416, 1.94595),  # 10
        (9.1735, d11, None),
        (INF, d12, None),
        (4.9316, 0.661, 1.6968),
        (-2.413, 0.119, 1.68893),
        (-4.8632, d15, None),  # 15
        (-5.5705, 0.119, 1.55332),
        (14.9629, d17, None),
        (4.3855, 0.434, 1.618),
        (-2.8631, 0.099, 1.59551),
        (2.4746, d20, None),  # 20
        (3.1282, 0.625, 1.618),
        (-3.0828, 0.109, 1.90366),
        (-5.2078, d23, None),
        (INF, 0.184, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7848028B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
