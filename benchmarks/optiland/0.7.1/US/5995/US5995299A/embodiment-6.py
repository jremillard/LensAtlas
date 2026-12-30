"""Zoom lens, 7 elements, 36.68 to 87.92 mm, f/5.05 to 12.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (6.0966, 10.1195),
    2: (1.5, 45.69281),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.91468784, 0.0002498859204108, 2.53620557552e-07, 1.127943378e-07, -7.621912839e-09),
    3: (7.98101584, 1.528856127e-05, 3.062646493e-06, 2.382370894e-07, -2.957051619e-09),
    11: (1.06181303, -7.613346094e-05, -1.86410334e-06, 7.153711129e-09, -3.230579788e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (8.016, 2.0, 1.48749),  # 1
        (-27.215, 0.13, None),
        (-18.236, 0.98, 1.883),
        (14.501, 1.61, None),
        (-31.638, 1.7, 1.48749),  # 5
        (-9.507, 1.52, None),
        (-171.738, 1.56, 1.5927),
        (-14.553, 0.95, None),
        (INF, d9, None),
        (-96.901, 1.95, 1.68893),  # 10
        (-16.784, 1.9, None),
        (-11.082, 0.78, 1.883),
        (-52.602, 2.77, None),
        (-8.775, 0.8, 1.883),
        (-16.572, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5995299A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
