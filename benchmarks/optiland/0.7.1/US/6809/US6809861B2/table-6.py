"""End lens with cylinders for the illumination of a stereo microscope, 68.9 and 90 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.48  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, -0.00052471, 4.199e-07, -5.7787e-09, 3.6132e-11, -7.439e-14),
    14: (0.0, -0.0061257, 1.349e-06, -6.6113e-09, 3.5463e-11, -5.8248e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (INF, -10.0, None),
    (55.175, 2.5, 1.60711),
    (27.629, 11.0, None),
    (INF, 15.0, 1.52236),  # 5
    (INF, 15.0, 1.52236),
    (INF, 5.0, None),
    (71.316, 8.5, 1.41623),
    (INF, 8.0, None),
    (INF, 16.0, 1.52236),  # 10
    (INF, 16.0, 1.52236),
    (INF, 6.5, None),
    (INF, 8.5, 1.41623),
    (-64.667, 3.5, None),
    (INF, 16.0, 1.52236),  # 15
    (INF, 16.0, 1.52236),
    (INF, 78.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809861B2/table-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf_y"] = focus(lens)
out["bf_x"] = focus(lens)
out["f_y"] = None  # this program cannot calculate it
out["f_x"] = None  # this program cannot calculate it
print(json.dumps(out))
