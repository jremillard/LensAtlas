"""Miniature camera lens, 5 elements, 4.549 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.57951

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.33237, 0.0034378, 0.0038374, -0.003532, 0.0064216, 0.010336, -0.0098057),
    3: (-30.0, 0.039813, -0.0016793, 0.016248, 0.012872, -0.00076262, -0.0060888),
    4: (-1.9269, -0.041546, 0.036, -0.0014197, -0.0013368, -0.0018049, -0.0014206),
    5: (-6.492, 0.016004, 0.027946, -0.01017, 0.00087064, -0.0014371, 0.00087548),
    6: (-30.0, -0.026372, -0.001285, 0.0086676, 0.0020735, 0.0003347, -0.00050924),
    7: (1.138, -0.014195, -0.0040305, -0.00013371, 0.00079556, 0.00028981, 8.3163e-05),
    8: (-0.055814, 0.014907, 0.0011162, 0.00065121, -0.00027243, -3.9159e-05, 2.8576e-05),
    9: (-3.09, -0.042743, 0.018426, -0.0022844, 0.00011276, -1.3921e-05, 4.8328e-06),
    10: (22.413, -0.046008, 0.0072016, -0.00015438, -0.00011167, 2.4325e-05, -1.589e-06),
    11: (-7.4294, -0.034065, 0.0062038, -0.00091923, 7.4308e-05, -3.1095e-06, 6.1432e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (2.035, 0.74, 1.5447),
    (-17.714, 0.05, None),
    (6.907, 0.3, 1.632),
    (2.092, 0.488, None),  # 5
    (-24.385, 0.748, 1.5447),
    (-3.666, 0.434, None),
    (-2.349, 0.716, 1.5447),
    (-1.231, 0.59, None),
    (-16.054, 0.45, 1.5447),  # 10
    (1.55, 0.6, None),
    (INF, 0.145, 1.51633),
    (INF, 0.44, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8659838B2/example-4")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
lens = build(ROWS, angle=37.602)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
