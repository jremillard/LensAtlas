"""US8659841B2/table-3: wide-angle lens, 6 elements, 3.22 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.22 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.501, 0.88, (1.8042, 46.5)),  # 1
    (7.3, 3.93, None),
    (16.0, 0.88, (1.6968, 55.5)),
    (4.744, 5.51, None),
    (36.168, 7.25, (1.80518, 25.5)),  # 5
    (-11.006, 1.75, None),
    (INF, 2.143, None),  # 7: stop
    (-16.684, 1.42, (1.78472, 25.7)),
    (3.592, 3.9, (1.744, 44.9)),
    (-14.059, 0.1, None),  # 10
    (12.803, 2.35, (1.6968, 55.5)),
    (-29.0, 8.0, None),
    (INF, 1.05, (1.5168, 64.2)),
    (INF, 0.50022, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8659841B2/table-3")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
