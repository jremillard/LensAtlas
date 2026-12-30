"""Camera lens, 7 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d13
    1: (INF, 0.1105, 0.0399, 0.728921),
    2: (2.7434, 0.1433, 0.0072, 1.272276),
}


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (1.0374, 0.0441, 1.60311),  # 1
        (-3.1766, 0.0029, None),
        (0.3886, 0.0509, 1.6968),
        (0.8124, 0.0292, None),
        (11.6038, 0.0783, 1.59551),  # 5
        (0.3103, d6, None),
        (-0.3637, 0.0198, 1.5927),
        (2.8878, 0.0768, 1.6968),
        (-0.5946, 0.0029, None),
        (-4.8265, 0.0438, 1.7725),  # 10
        (-0.5267, d11, None),
        (-0.5765, 0.0297, 1.51633),
        (-0.6648, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4464023A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
