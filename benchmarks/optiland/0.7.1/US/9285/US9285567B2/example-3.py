"""US9285567B2/example-3: wide-angle lens, 8 elements, 2.022 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.022 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.6095, 1.888, (1.7725, 49.6)),  # 1
    (4.9526, 3.027, None),
    (INF, 0.8, (1.618, 63.33)),
    (3.267, 3.305, None),
    (15.97196, 3.004, (1.84666, 23.78)),  # 5
    (-15.97196, 3.0, (1.801, 34.97)),
    (-6.54736, 0.1, None),
    (INF, 0.1, None),  # 8: stop
    (4.13306, 2.11, (1.497, 81.54)),
    (-4.13306, 0.6, (1.84666, 23.78)),  # 10
    (5.34233, 0.242, None),
    (43.66346, 2.0, (1.6223, 53.17)),
    (-5.1416, 0.1, None),
    (8.33153, 2.5, (1.72916, 54.68)),
    (INF, 0.5, None),  # 15
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.022, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285567B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
