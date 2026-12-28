"""US6078435A/embodiment-2: zoom lens, 8 elements, 55 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 55 / 4.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.732, 3.52, (1.57501, 41.5)),  # 1
    (6072.068, 0.1, None),
    (74.525, 1.8, (1.8061, 40.9)),
    (19.698, 7.14, None),
    (-1323.476, 1.6, (1.51633, 64.1)),  # 5
    (34.825, 3.31, None),
    (29.618, 3.44, (1.78472, 25.7)),
    (62.443, 9.73, None),
    (INF, 1.07, None),  # 9: stop
    (38.665, 3.5, (1.62299, 58.2)),  # 10
    (-84.099, 0.1, None),
    (19.266, 4.0, (1.53172, 48.9)),
    (130.704, 0.65, None),
    (-116.615, 7.0, (1.71736, 29.5)),
    (17.282, 3.8, None),  # 15
    (154.509, 3.5, (1.51633, 64.1)),
    (-29.124, 70.06, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6078435A/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
