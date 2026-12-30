"""Camera lens, 7 elements, 51.6 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d13
    1: (INF, 13.4, 0.8, 38.354569),
    2: (365.642, 15.416, 2.413, 45.208332),
}


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (54.0, 4.5, 1.77279),  # 1
        (3692.059, 0.1, None),
        (26.393, 5.0, 1.87739),
        (41.356, 1.8, None),
        (85.078, 1.5, 1.69895),  # 5
        (18.695, d6, None),
        (-17.947, 1.5, 1.7552),
        (-200.0, 6.2, 1.78797),
        (-27.271, 0.1, None),
        (-142.734, 4.6, 1.77279),  # 10
        (-33.578, d11, None),
        (143.0, 2.2, 1.80411),
        (-519.733, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4621909A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["m_2"] = magnification(lens)
print(json.dumps(out))
