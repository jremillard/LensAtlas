"""Camera lens, 6 elements, 4.52 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0007601767, -8.094318e-06, 4.087838e-08, 8.548601e-10),
    2: (0.0, 0.001006182, -3.737725e-05, 5.02199e-07, -2.554661e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, 1.6966),  # 1
    (-26.24, 0.2, None),
    (-25.771, 0.9, 1.77621),
    (4.521, 1.2, None),
    (14.142, 2.6, 1.85504),  # 5
    (-14.552, 4.8, None),
    (-15.033, 0.7, 1.85504),
    (4.738, 3.6, 1.71615),
    (-6.163, 0.2, None),
    (10.18, 2.5, 1.83962),  # 10
    (-102.999, 2.0, None),
    (INF, 2.3, 1.51825),
    (INF, 3.308396, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999338A/embodiment-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
print(json.dumps(out))
