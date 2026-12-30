"""Compact plastic camera lens, f = 8.709 mm, F/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.010789, 0.000437, 3.4575e-05, 8.5312e-06),
    2: (0.0, 0.008419, 8.2533e-05, 8.7405e-05, -6.4345e-06),
    4: (0.0, 0.002926, 0.000486, 5.2554e-06, 1.9254e-06),
    5: (-0.5, 0.003504, 7.6571e-05, 0.000364, -4.536e-05),
    6: (0.0, 0.004121, 0.002268, 0.000353, 2.1025e-05),
    7: (0.0, -0.009885, 0.00066, 7.187e-05, -1.1261e-05),
    8: (0.0, -0.003873, -7.1717e-05, 4.572e-05, -2.1033e-06),
    9: (0.0, 0.004438, 0.000142, -1.163e-05, 2.0009e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.702181, 0.993383, 1.492067),  # 1
    (-3.057447, 3.503, None),
    (INF, 1.526, None),
    (5.478221, 2.593481, 1.492067),
    (-5.441035, 1.255, None),  # 5
    (-2.181334, 1.0, 1.590088),
    (21.138383, 0.8, None),
    (7.220047, 2.505124, 1.492067),
    (-3.781015, 1.28, None),
    (INF, 0.5, 1.518721),  # 10
    (INF, 0.0, None),
    (INF, 1.4, 1.55),
    (INF, 0.0, None),
    (INF, 1.0, 1.518721),
    (INF, 3.096984, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414802B1/table-5")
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
