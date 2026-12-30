"""Zoom lens, 9 elements, 15 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (-0.168233, -5.59326e-08, 1.64888e-10),
    7: (-0.755918, 1.61978e-05, -4.29937e-07),
    12: (0.0, -0.00022386, -1.06579e-06),
    16: (0.0, -3.68018e-06, 2.28552e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.985, 2.499, 1.734359),  # 1
    (31.271, 13.466, 1.622857),
    (180.118, 0.05, None),
    (60.986, 5.533, 1.622857),
    (184.952, 19.067, None),  # 5
    (-318.707, 0.94, 1.591288),
    (11.422, 7.021, None),
    (-10.909, 0.636, 1.591288),
    (-136.669, 3.649, None),
    (135.62, 1.848, 1.734359),  # 10
    (-24.21, 16.404, None),
    (-39.414, 10.0, 1.615176),
    (-7.702, 0.705, 1.812529),
    (-13.685, 0.969, None),
    (-99.112, 2.417, 1.622857),  # 15
    (-14.931, 22.2, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4416518A/table-vii")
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
