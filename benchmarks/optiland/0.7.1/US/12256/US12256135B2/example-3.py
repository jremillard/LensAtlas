"""Camera lens, 6 elements, 12.64 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -0.00418307, 0.00149689, -0.000847348, 0.000267501, -3.97751e-05, 2.16051e-06),
    8: (0.0, -0.00216772, 0.000573321, -0.000135772, 2.41817e-05, -1.37987e-06, -9.50059e-09),
    9: (-4.70448, -0.0276003, 0.00561591, -0.00138408, 0.000230576, -2.32076e-05, 9.7959e-07),
    10: (0.0, 0.0012798, 5.55638e-05, -5.37022e-06, 9.26509e-07, -6.95746e-08, 2.53834e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.707, 1.13, 1.618),  # 1
    (9.145, 1.07, None),
    (INF, 0.88, None),
    (-13.939, 0.4, 1.60342),
    (4.094, 1.49, 1.8515),  # 5
    (-10.702, 0.16, None),
    (-20.317, 0.92, 1.6356),
    (16.176, 2.24, None),
    (-2.684, 1.11, 1.6707),
    (-4.213, 0.07, None),  # 10
    (144.002, 2.21, 1.90366),
    (-15.708, 4.177486, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-3")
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
