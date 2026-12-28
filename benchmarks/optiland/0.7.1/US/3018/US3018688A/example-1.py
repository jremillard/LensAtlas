"""US3018688A/example-1: camera lens, 4 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # the stop is behind it, no result depends on that
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.62, 8.26, (1.517, 64.5)),  # 1
    (-272.37, 0.47, None),
    (29.86, 7.32, (1.541, 59.9)),
    (37.94, 6.22, None),
    (-239.42, 1.85, (1.649, 33.8)),  # 5
    (26.74, 26.96, None),  # 6: stop
    (97.08, 6.69, (1.541, 59.9)),
    (-59.96, 60.61, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3018688A/example-1")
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
