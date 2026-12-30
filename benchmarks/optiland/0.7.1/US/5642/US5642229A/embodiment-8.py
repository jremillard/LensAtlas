"""Projection lens for a television tube, 142.4 mm, F/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2979.134  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (13.9957, 9.391e-09, -8.034e-12, -2.511e-16, 7.066e-20),
    4: (7.2491, 1.297e-07, -7.643e-12, 6.216e-16, -8.627e-20),
    7: (3.8184, -6.132e-08, -8.261e-13, -6.021e-15, 8.44e-19),
    8: (-8.8269, -1.166e-07, -2.137e-13, -2.224e-15, 6.832e-19),
    9: (-8.6052, -8.375e-07, 1.575e-10, -2.366e-13, 6.846e-17),
    10: (12.439, -8.929e-07, 1.214e-10, -2.262e-13, 6.555e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (139.111, 13.883, 1.5891),  # 1
    (242.301, 11.307, None),
    (861.722, 4.0, 1.492),
    (245.575, 54.71, None),
    (149.29, 25.514, 1.5891),  # 5
    (-326.068, 17.0, None),
    (227.954, 10.661, 1.492),
    (2650.844, 53.684, None),
    (195.047, 9.586, 1.492),
    (590.907, 24.224, None),  # 10
    (-67.664, 3.0, 1.62),
    (INF, 11.0, 1.3997),
    (INF, 11.0, 1.5374),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5642229A/embodiment-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))
