"""Miniature camera lens, 4 elements, 4.527 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.784, 0.0018251, -0.012618, -0.065211, 0.043236, -0.03515, 0.0),
    2: (20.506, -0.034898, -0.07211, -0.0066523, 0.092343, -0.057511, 0.0),
    3: (0.0, 0.063988, -0.093312, 0.044775, 0.13317, -0.07623, 0.0),
    4: (17.235, 0.077353, -0.063338, 0.0058386, 0.038186, -0.016348, 0.0),
    5: (-5.9252, -0.13951, 0.0069603, -0.062959, 0.10194, -0.076569, 0.0),
    6: (-0.74952, 0.01847, -0.023288, 0.017085, 0.002451, 7.2954e-05, 0.0),
    7: (-23.215, -0.088328, 0.030437, -0.0049281, 0.00040738, -1.2326e-05, -3.9335e-07),
    8: (-10.372, -0.054217, 0.011467, -0.0024241, 0.0002666, -1.1931e-05, -3.9225e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.878, 0.7, 1.583),  # 1
    (-6.551, 0.1, None),
    (-10.613, 0.4, 1.614),
    (4.335, 0.84, None),
    (-1.303, 0.42, 1.614),  # 5
    (-1.475, 0.17, None),
    (2.69, 0.9, 1.544),
    (2.001, 0.3, None),
    (INF, 0.145, 1.517),
    (INF, 1.09511, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646552B2/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
