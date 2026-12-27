"""US8054562B2/example-3: camera lens, 6 elements, 8.11 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.11 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.56, 1.2, (1.5168, 64.2)),  # 1
    (3.96, 0.88, None),
    (8.23, 3.55, (1.834, 37.2)),
    (-41.19, 0.68, None),
    (INF, 0.55, None),  # 5: stop
    (-12.89, 1.18, (1.9229, 18.9)),
    (14.86, 0.27, None),
    (20.44, 3.05, (1.8348, 42.7)),
    (-6.28, 0.14, None),
    (13.88, 4.07, (1.8348, 42.7)),  # 10
    (-14.49, 0.41, None),
    (-8.36, 1.46, (1.7847, 26.3)),
    (23.34, 2.65, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8054562B2/example-3")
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
