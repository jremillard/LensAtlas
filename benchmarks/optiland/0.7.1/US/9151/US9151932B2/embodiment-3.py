"""Mirror telephoto lens, 390 mm, f/5.11. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d13, d18, d20
    1: (INF, 1.26, 76.4711, 1.029071),
    2: (4000.0, 22.26, 55.47098, 1.038376),
}


def rows(d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (404.821, 8.0, 1.5168),  # 1
        (-962.912, 66.05, None),
        (-165.549, 6.0, 1.5168),
        (-255.521, -6.0, "mirror"),
        (-165.549, -63.05, None),  # 5
        (-75.195, -4.0, 1.6516),
        (-189.522, -1.0, None),
        (-1200.0, -2.0, 1.72342),
        (-180.628, 2.0, "mirror"),
        (-1200.0, 1.0, None),  # 10
        (-189.522, 4.0, 1.6516),
        (-75.195, 28.0, None),
        (INF, d13, None),
        (-238.281, 3.5, 1.7995),
        (-30.786, 1.5, 1.691),  # 15
        (32.627, 10.85, None),
        (42.837, 4.0, 1.51823),
        (INF, d18, None),
        (INF, 2.8, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151932B2/embodiment-3")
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
