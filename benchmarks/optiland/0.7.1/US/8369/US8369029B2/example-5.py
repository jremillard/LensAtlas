"""Miniature camera lens, 5 elements, 4.46 mm, f/2.60. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3
    1: (0.117,),
    2: (0.213,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.5821, 0.235949, -0.25142, 0.326068, -0.257855, 0.109701, -0.00535551),
    2: (-10.0, 0.0209232, 0.0542368, -0.105871, 0.158708, -0.0694658, 0.0104645),
    4: (-7.62658, -0.0459845, 0.0527382, -0.0329685, -0.0994128, 0.219417, -0.157843),
    5: (-1.0, -0.0844846, 0.046222, -0.0693804, -0.0210319, 0.0429524, -0.0334595),
    6: (0.0, -0.22496, -0.139479, 0.130917, -0.036578, 0.0558152, 0.0),
    7: (0.0, -0.114818, -0.135318, 0.136539, -0.0340275, 0.0267211, 0.0),
    8: (0.0, 0.19445, 0.0410035, -0.24429, 0.296796, -0.162558, 0.0336143),
    9: (-3.11379, -0.0508005, 0.164555, -0.119046, 0.0592069, -0.0207759, 0.00327157),
    10: (-1.0, -0.00963755, -0.019893, 0.0089183, -0.00083736, -0.000129302, 2.08878e-05),
    11: (-11.6549, -0.0525059, 0.0170616, -0.00674919, 0.00145016, -0.000162119, 7.55832e-06),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (1.792566, 0.578, 1.603),  # 1
        (26.568405, 0.06, None),
        (INF, d3, None),
        (9.881469, 0.265, 1.65),
        (2.972925, 0.523, None),  # 5
        (-6.556053, 0.283, 1.65),
        (-9.214037, 0.277, None),
        (-1.653907, 0.455, 1.544),
        (-1.096819, 0.246, None),
        (42.735043, 1.186, 1.53),  # 10
        (2.414376, 0.8, None),
        (INF, 0.3, 1.516),
        (INF, 0.314, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369029B2/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
