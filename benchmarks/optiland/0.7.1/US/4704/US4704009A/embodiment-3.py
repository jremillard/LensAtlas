"""Projection television lens, 106.061 mm F/1.15, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-105.058, -8.85701e-09, -4.18169e-13, -1.4281e-15, 1.9759e-20),
    2: (171.773, 5.48652e-08, 2.24762e-11, -4.70651e-15, 2.79996e-19),
    3: (-0.099413, -5.08379e-08, 2.23594e-11, -1.49012e-14, 4.30892e-18),
    4: (-1014.5, 5.44324e-07, 7.39177e-12, 5.61455e-15, 2.03552e-18),
    7: (-0.162178, -4.45342e-06, 3.3069e-09, -1.92313e-12, 2.46073e-16),
    8: (-153904.0, -1.07453e-06, 1.03154e-09, -3.63398e-13, 4.70098e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1370.0, 8.91, 1.49383),  # 1
    (1151.265, 112.0, None),
    (65.742, 21.0, 1.49383),
    (1159.807, 9.94, None),
    (374.412, 13.5, 1.59143),  # 5
    (-192.558, 57.25, None),
    (-53.484, 4.0, 1.49383),
    (-5412.695, 18.96, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
