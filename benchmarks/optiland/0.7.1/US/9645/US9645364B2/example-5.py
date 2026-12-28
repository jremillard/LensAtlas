"""US9645364B2/example-5: wide-angle lens, 11 elements, 1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 1 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.4534, 0.6434, (1.90366, 31.31)),  # 1
    (3.5169, 1.3549, None),
    (9.3471, 0.2872, (1.85026, 32.27)),
    (2.3994, 1.5916, None),
    (-7.0031, 0.2863, (1.618, 63.33)),  # 5
    (3.8852, 0.9849, None),
    (16.8393, 1.3167, (1.80518, 25.42)),
    (-7.7258, 0.0956, None),
    (6.8951, 1.072, (1.8061, 40.93)),
    (-6.8951, 0.6424, None),  # 10
    (-4.9662, 0.2862, (1.6968, 55.53)),
    (-1207.2236, 0.7483, None),
    (INF, 0.0358, None),  # 13: stop
    (32.5751, 0.2531, (1.5168, 64.2)),
    (4.0774, 0.0358, None),  # 15
    (4.0152, 1.0906, (1.437, 95.1)),
    (-1.3191, 0.2997, (1.84666, 23.78)),
    (-1.9817, 0.0715, None),
    (3.9926, 1.0459, (1.84666, 23.78)),
    (1.8223, 1.0731, (1.618, 63.33)),  # 20
    (-7.1594, 0.1788, None),
    (INF, 0.5365, (1.5168, 64.2)),
    (INF, 1.8311, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9645364B2/example-5")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
