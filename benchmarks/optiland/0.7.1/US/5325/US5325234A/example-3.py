"""US5325234A/example-3: telephoto lens, 9 elements, 194.99 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # the stop is behind it, no result depends on that
EPD = 194.99 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (118.908, 7.95, (1.48749, 70.2)),  # 1
    (-2636.865, 0.2, None),
    (51.123, 11.52, (1.497, 81.6)),
    (164.776, 0.93, None),
    (43.35, 9.06, (1.497, 81.6)),  # 5
    (91.353, 1.32, None),
    (136.23, 2.5, (1.60342, 38)),
    (30.814, 22.85, None),
    (85.131, 3.82, (1.48749, 70.2)),
    (221.111, 4.68, None),  # 10: stop
    (1222.499, 5.08, (1.7495, 35.3)),
    (-41.415, 2.0, (1.7, 48.1)),
    (41.415, 25.0, None),
    (-45.697, 2.0, (1.80518, 25.4)),
    (-60.076, 5.67, None),  # 15
    (92.618, 4.43, (1.54072, 47.2)),
    (-92.618, 67.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5325234A/example-3")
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
