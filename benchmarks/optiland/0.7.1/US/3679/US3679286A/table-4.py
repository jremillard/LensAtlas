"""US3679286A/table-4: stereo microscope zoom objective, 8 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, object distance, l1, l2, l3
    1: (7.53, 150.65, 4.97, 66.35, 3.24),
    2: (7.53, 150.65, 29.61, 13.31, 31.64),
}


def rows(l1, l2, l3):
    """Radius, thickness, index."""
    return [
        (41.912, 2.5, 1.7243),  # 1
        (20.113, 5.5, 1.5821),
        (-84.93, l1, None),
        (-30.839, 2.5, 1.7685),
        (-15.399, 1.5, 1.5917),  # 5
        (42.963, l2, None),
        (46.007, 1.5, 1.7342),
        (22.01, 3.0, 1.5749),
        (-62.106, l3, None),
        (-95.429, 1.5, 1.5749),  # 10
        (150.205, 1.5, 1.7343),
        (INF, 172.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3679286A/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
    out[f"image_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
