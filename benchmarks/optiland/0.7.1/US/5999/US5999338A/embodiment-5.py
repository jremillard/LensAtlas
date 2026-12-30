"""Camera lens, 6 elements, 4.52 mm, f/2.4. Optiland 0.7.1.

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
    1: (0.0, 0.0008340849, -5.165226e-06, 4.138435e-08, 3.616587e-10),
    2: (0.0, 0.001139223, -4.197948e-05, 4.103195e-07, -8.943252e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (412.575, 3.1, 1.49217),  # 1
    (-24.916, 0.2, None),
    (-25.106, 0.7, 1.71615),
    (4.5, 1.1, None),
    (14.011, 2.5, 1.85504),  # 5
    (-14.811, 5.0, None),
    (-15.111, 0.7, 1.85504),
    (4.731, 3.6, 1.71615),
    (-6.126, 0.2, None),
    (9.873, 2.5, 1.83962),  # 10
    (-89.575, 2.0, None),
    (INF, 2.3, 1.51825),
    (INF, 2.954732, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999338A/embodiment-5")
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
