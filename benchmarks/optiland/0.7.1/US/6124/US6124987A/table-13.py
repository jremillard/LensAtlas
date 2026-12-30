"""Zoom lens, 6 elements, 6.70301 to 18.7314 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (17.68941, 3.90536, 1.50016, 1.005629),
    2: (6.48512, 3.90536, 5.82729, 1.000515),
    3: (1.49746, 3.90536, 11.21016, 0.988174),
    4: (17.68941, 3.75113, 1.65378, 1.006077),
    5: (6.48512, 3.56094, 6.17119, 1.001768),
    6: (1.49746, 3.18851, 11.927, 0.988704),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.01131, 0.000360401, -1.081e-05, 2.07464e-07, -1.52878e-09),
    3: (-0.156196, -0.00073525, 2.80241e-06, 1.57238e-08, -9.12428e-09),
    4: (0.038156, -0.000771077, -6.03721e-07, -1.13844e-07, -4.34769e-09),
    5: (-0.055479, -4.86257e-05, 4.67089e-06, 2.16689e-07, -1.10684e-07),
    6: (-1.2e-05, -0.000149226, 4.94609e-06, 1.83529e-06, -3.54009e-07),
    8: (0.136297, -0.000932601, -4.73757e-05, -3.83467e-06, -1.21256e-06),
    9: (0.000627, 6.8903e-05, -4.68294e-06, -1.83805e-05, -1.85506e-07),
    12: (0.0119, 0.00016858, 2.98986e-05, -3.57074e-06, 1.56336e-07),
    13: (-2.1e-05, 0.000226226, 2.18076e-05, -2.16609e-06, 8.20725e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (35.75967, 0.8, 1.8042),  # 1
        (6.12408, 2.413288, None),
        (10.5718, 1.781654, 1.84666),
        (17.283, d4, None),
        (6.12247, 1.796105, 1.598696),  # 5
        (217.91165, 0.270118, None),
        (INF, 2.229062, None),
        (6.75668, 1.505886, 1.72178),
        (37.21486, 0.322557, None),
        (-32.11284, 0.8, 1.84666),  # 10
        (5.51958, d11, None),
        (13.30602, 3.086894, 1.674753),
        (-104.66604, d13, None),
        (INF, 2.9, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6124987A/table-13")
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:13], first=5))
out["f_e6"] = focal_length(build(table[11:13], first=12))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
