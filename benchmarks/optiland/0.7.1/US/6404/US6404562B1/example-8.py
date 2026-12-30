"""Zoom lens, 6 elements, 39.6 to 110.6 mm, f/3.9 to 11.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.53, 8.432617),
    2: (8.54, 33.746909),
    3: (3.8, 75.709448),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (9.0599, -0.00016122, 3.1527e-06, -1.4541e-08, 8.6405e-11),
    4: (-19730.0, -0.00016689, 2.684e-06, -1.3752e-09, -7.4763e-11),
    5: (-40.104, -2.5746e-05, -9.6321e-08, 7.5206e-09, -7.64e-11),
    9: (70.703, 0.00013157, 5.099e-07, 3.6091e-09, 3.2895e-11),
    10: (-16.244, 2.9156e-05, 9.5216e-07, -8.1202e-09, 1.176e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 2.0, 1.54814),  # 1
        (-90.0, 1.2, None),
        (-29.398, 1.8, 1.583),
        (510.396, 4.3, None),
        (58.16, 2.4, 1.525),  # 5
        (-56.226, 0.5, None),
        (-311.813, 4.5, 1.48749),
        (-16.559, d8, None),
        (-84.055, 2.2, 1.525),
        (-85.521, 6.3, None),  # 10
        (-10.986, 1.5, 1.6968),
        (-27.116, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
