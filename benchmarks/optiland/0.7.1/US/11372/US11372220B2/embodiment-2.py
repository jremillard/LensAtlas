"""Folded mirror tele lens for a phone camera, 20.075 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00029673, 1.08e-05, -1.2154e-06, 1.368e-07, -9.6539e-09, 4.0759e-10, -1.0179e-11, 1.3878e-13, -7.9553e-16),
    2: (0.0, -0.00074311, 2.0448e-05, 2.4449e-07, -6.8341e-08, 3.4981e-09, -8.3229e-11, 8.5525e-13, -1.7604e-15, 0.0),
    4: (0.4315, -0.00062381, 0.00016211, -1.8133e-05, 1.1252e-06, -4.0281e-08, 8.6278e-10, -1.101e-11, 7.9096e-14, -2.2534e-16),
    5: (0.098095, -0.00012121, 4.2336e-05, -4.7297e-06, 2.791e-07, -9.5413e-09, 1.9757e-10, -2.5104e-12, 2.0368e-14, -1.0031e-16),
    6: (0.4315, -0.00062381, 0.00016211, -1.8133e-05, 1.1252e-06, -4.0281e-08, 8.6278e-10, -1.101e-11, 7.9096e-14, -2.2534e-16),
    7: (0.0, -0.00074311, 2.0448e-05, 2.4449e-07, -6.8341e-08, 3.4981e-09, -8.3229e-11, 8.5525e-13, -1.7604e-15, 0.0),
    8: (-0.565, 0.00070435, -0.0044232, 0.0056931, -0.0045018, 0.0022137, -0.00067402, 0.00012367, -1.2562e-05, 5.4315e-07),
    9: (0.0, -0.00074311, 2.0448e-05, 2.4449e-07, -6.8341e-08, 3.4981e-09, -8.3229e-11, 8.5525e-13, -1.7604e-15, 0.0),
    10: (0.0, -0.001794, 0.00074713, 0.0094977, -0.010907, 0.0071291, -0.003038, 0.00079411, -0.00011239, 6.5918e-06),
    11: (0.0, -0.072542, 0.11405, -0.11683, 0.10022, -0.06219, 0.025655, -0.0066246, 0.00096232, -5.9223e-05),
    12: (0.0, -0.13174, 0.12915, -0.11688, 0.098577, -0.065194, 0.029471, -0.008383, 0.0013435, -9.1877e-05),
    13: (0.0, -0.071386, 0.041586, -0.03007, 0.021124, -0.011572, 0.00431, -0.0010062, 0.00013206, -7.4075e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.06493, 3.241, 1.8052),  # 1
    (-71.82522, -0.03, None),
    (INF, 1.595, None),
    (-11.1648, 0.9, 1.7503),
    (-13.71946, -0.9, "mirror"),  # 5
    (-11.1648, -1.565, None),
    (-71.82522, -2.925, 1.8052),
    (-7.52371, 2.925, "mirror"),
    (-71.82522, 0.169, None),
    (-7.84643, 0.99, 1.5346),  # 10
    (-3.82643, 0.231, None),
    (92.02379, 1.0, 1.5346),
    (4.58532, 0.6, None),
    (INF, 0.21, 1.5168),
    (INF, 0.8, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11372220B2/embodiment-2")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:13], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
