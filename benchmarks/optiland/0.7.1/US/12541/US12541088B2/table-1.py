"""US12541088B2/table-1: camera lens, 7 elements, 1 mm, f/6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 6.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2048, (1.768, 71.7)),  # 1
    (INF, 0.1638, None),
    (4.2709, 0.2375, (1.88299, 40.78)),
    (0.9212, 0.2211, None),
    (INF, 0.3907, (2.001, 29.13)),  # 5
    (INF, 0.0136, None),
    (INF, 0.4916, (2.001, 29.13)),
    (INF, 0.6731, (2.001, 29.13)),
    (INF, 0.4918, (2.001, 29.13)),
    (INF, 0.0287, None),  # 10: stop
    (INF, 0.516, (2.0509, 26.94)),
    (-3.3231, 0.475, None),
    (-2.8708, 0.6552, (1.62299, 58.16)),
    (-0.9212, 0.303, (1.88299, 40.78)),
    (-1.5565, 0.0819, None),  # 15
    (INF, 0.5651, (1.43875, 94.66)),
    (-1.8988, 0.0819, None),
    (2.3406, 0.647, (1.694, 56.29)),
    (-2.3406, 0.2457, (2.0509, 26.94)),
    (7.4399, 0.823, None),  # 20
    (INF, 1.5562, (1.88299, 40.78)),
    (INF, -0.026422, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-1")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
