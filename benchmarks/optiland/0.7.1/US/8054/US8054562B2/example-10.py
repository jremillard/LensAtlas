"""US8054562B2/example-10: camera lens, 6 elements, 5.83 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.83 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.64, 2.0, (1.755, 52.3)),  # 1
    (3.17, 1.24, None),
    (7.24, 2.6, (1.8348, 42.7)),
    (-11.19, 0.6, None),
    (-6.95, 0.8, (1.7618, 26.5)),  # 5
    (6.95, 0.35, None),
    (INF, 0.1, None),  # 7: stop
    (17.96, 2.8, (1.755, 52.3)),
    (-5.34, 0.1, None),
    (10.26, 3.5, (1.804, 46.6)),  # 10
    (-8.06, 0.99, None),
    (-6.04, 0.8, (1.9229, 18.9)),
    (-69.44, 1.69, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8054562B2/example-10")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
