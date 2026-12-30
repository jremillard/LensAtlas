"""Optics of a head-mounted display for both eyes, 45 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.94  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 4.901794e-06, 3.678384e-09),
    4: (0.0, -4.901794e-06, -3.678384e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 30.0, None),  # 1
    (73.399, 10.0, 1.490082),
    (-33.651, 1.0, None),
    (33.651, 10.0, 1.490082),
    (-73.399, 72.0, None),  # 5
    (INF, 30.0, None),
    (-70.722, -30.0, "mirror"),
    (INF, -1.5, 1.522489),
    (INF, -30.05, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739955A/table-a")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
out["bf"] = focus(lens)
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
