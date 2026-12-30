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
    1: (0.0, 0.0005960671, -8.640657e-06, -8.625086e-08, 1.619306e-09),
    2: (0.0, 0.0009143308, -4.14391e-05, 6.910621e-07, -4.236005e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.5, 1.77621),  # 1
    (-38.497, 0.2, None),
    (30.0, 0.7, 1.83962),
    (4.5, 1.3, None),
    (18.069, 2.5, 1.85504),  # 5
    (-17.387, 5.2, None),
    (-13.225, 0.7, 1.85504),
    (4.6, 3.4, 1.73234),
    (-6.028, 0.2, None),
    (9.285, 2.5, 1.83962),  # 10
    (-116.815, 2.0, None),
    (INF, 2.3, 1.51825),
    (INF, 2.710352, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999338A/embodiment-4")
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
