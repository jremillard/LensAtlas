"""Camera lens, 6 elements, 4.35 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0007909541, -8.001176e-06, 4.050043e-08, 7.635682e-10),
    2: (0.0, 0.00101723, -3.73648e-05, 5.042474e-07, -2.393882e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (381.0, 2.6, 1.6966),  # 1
    (-25.534, 0.2, None),
    (-26.421, 0.7, 1.77621),
    (4.521, 1.8, None),
    (13.931, 2.5, 1.85504),  # 5
    (-14.273, 4.6, None),
    (-15.199, 0.7, 1.85504),
    (4.746, 3.4, 1.71615),
    (-6.135, 0.2, None),
    (10.048, 2.5, 1.83962),  # 10
    (-94.263, 2.0, None),
    (INF, 2.3, 1.51825),
    (INF, 2.716606, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999338A/embodiment-6")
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
