"""Zoom photo system for a microscope, 45 to 900 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d12, d18
    1: (151.643, 1.5, 5.057, 6.544),
    2: (46.2, 59.788, 45.224, 13.532),
    3: (40.821, 91.28, 1.008, 31.636),
}


def rows(d6, d9, d12, d18):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 171.0, None),  # 1
        (66.6272, 3.0, 1.834),
        (32.7099, 4.7856, 1.48749),
        (144.8633, 0.3, None),
        (43.4766, 4.9224, 1.48749),  # 5
        (-247.7255, d6, None),
        (224.5351, 2.8629, 1.6779),
        (19.6414, 1.9606, 1.64769),
        (41.213, d9, None),
        (32.0373, 2.2168, 1.68893),  # 10
        (23.0472, 2.7845, 1.497),
        (-56.8075, d12, None),
        (INF, 1.5, None),
        (58.8783, 1.937, 1.48749),
        (-723.778, 0.1, None),  # 15
        (8.5331, 1.0819, 1.834),
        (5.6682, 2.5777, 1.497),
        (-68.5936, d18, None),
        (-25.0547, 1.8, 1.79952),
        (4.4807, 2.0, 1.755),  # 20
        (7.9235, 2.4631, None),
        (-11.5664, 2.0, 1.755),
        (37.7158, 3.8464, 1.48749),
        (-7.5353, 0.4986, None),
        (14.991, 2.62, 1.788),  # 25
        (83.5118, 24.9988, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6807014B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
