"""Mirror telephoto lens, 390 mm, f/5.04. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d13, d16, d18, d20
    1: (INF, 1.26, 21.8791, 76.35443, 1.011176),
    2: (3849.97647, 20.17915, 2.95994, 76.35443, 1.019147),
}


def rows(d13, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (337.244, 9.0, 1.5168),  # 1
        (INF, 68.0, None),
        (-203.289, 8.0, 1.5168),
        (-286.926, -8.0, "mirror"),
        (-203.289, -65.0, None),  # 5
        (-91.576, -5.0, 1.56883),
        (-183.781, -0.7, None),
        (-934.948, -4.0, 1.7495),
        (-227.402, 4.0, "mirror"),
        (-934.948, 0.7, None),  # 10
        (-183.781, 5.0, 1.56883),
        (-91.576, 26.5, None),
        (INF, d13, None),
        (607.336, 3.23, 1.7495),
        (-39.368, 1.0, 1.697),  # 15
        (43.456, d16, None),
        (55.943, 4.0, 1.48749),
        (560.823, d18, None),
        (INF, 2.8, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151932B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
# The patent leaves out the minus sign.
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
