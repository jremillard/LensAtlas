"""Camera lens, 11 elements, 1 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    9: (-1.0, 0.0003018903),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.1254, 0.225586, 1.69766),  # 1
    (1.6774, 0.283246, None),
    (4.72183, 0.804452, 1.74855),
    (-6.03608, 0.202643, None),
    (2.3043, 0.151272, 1.78831),  # 5
    (0.9263, 0.65191, None),
    (-1.42395, 1.110675, 1.58725),
    (-2.48132, 0.557327, None),
    (34.75847, 0.333179, 1.58324),
    (-4.49128, 0.00592, None),  # 10
    (2.21649, 0.818633, 1.66838),
    (-15.46901, 0.257125, None),
    (-40.83014, 0.145921, 1.71241),
    (1.58895, 0.322577, None),
    (-23.68569, 0.10796, 1.80518),  # 15
    (1.8623, 0.664753, 1.6575),
    (-5.57027, 0.003278, None),
    (4.03129, 0.315353, 1.71228),
    (-6.81727, 0.001973, None),
    (2.15163, 0.360637, 1.70904),  # 20
    (INF, 1.6723, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-16")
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
