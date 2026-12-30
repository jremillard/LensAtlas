"""Camera lens, 5 elements, 16.004 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.1084, -0.00073713, -2.2276e-05, 8.9991e-07, -2.3214e-08, 2.9046e-10),
    2: (-1.7756, -0.0010961, -2.0793e-05, 1.5105e-06, -4.8231e-08, 6.9288e-10),
    4: (0.0, -2.7953e-05, -2.6147e-07, 4.978e-09, 6.7265e-10, 6.5113e-12),
    5: (0.0, 0.0002396, 1.5436e-06, 2.456e-08, -5.5382e-10, 3.4112e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.4775, 1.6831, 1.59),  # 1
    (6.3033, 5.3732, None),
    (INF, -0.173, None),
    (10.7406, 4.7164, 1.59),
    (-14.3999, 0.1, None),  # 5
    (20.5356, 3.2947, 1.5),
    (-13.9256, 4.6944, 1.67),
    (7.2325, 0.7613, None),
    (9.8042, 5.0, 1.75),
    (13.3262, 0.5, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.5, None),
    (INF, 0.5, 1.52),
    (INF, 0.5021, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-7")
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
# From surface 10, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
print(json.dumps(out))
