"""Compact plastic camera lens, f = 10 mm, F/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.016073, -0.001518, 0.000291, -2.1617e-05),
    3: (0.0, -0.014628, -0.001961, 1.8097e-05, -5.8687e-05),
    5: (0.0, 0.046559, -0.000971, -4.3232e-05, 8.7316e-05),
    6: (0.0, 0.028145, -0.000172, -0.000283, 4.1117e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.064874, 2.400264, 1.492403),  # 1
    (-7.562037, 0.248357, None),
    (3.722346, 2.31384, 1.492403),
    (-3.051072, 0.500484, None),
    (-2.329861, 1.033262, 1.595772),  # 5
    (-7.191681, 5.0, None),
    (INF, 0.8744, 1.519039),
    (INF, 4.315274, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414802B1/table-1")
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
