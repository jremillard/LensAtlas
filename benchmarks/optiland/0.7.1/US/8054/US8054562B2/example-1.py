"""US8054562B2/example-1: camera lens, 6 elements, 7 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0, 1.5, (1.5168, 64.2)),  # 1
    (3.42, 0.65, None),
    (5.49, 2.72, (1.8348, 42.7)),
    (-30.44, 0.5, None),
    (INF, 0.4, None),  # 5: stop
    (-9.61, 1.0, (1.9229, 18.9)),
    (17.59, 0.35, None),
    (-24.23, 2.25, (1.8348, 42.7)),
    (-4.81, 0.1, None),
    (7.85, 3.0, (1.8348, 42.7)),  # 10
    (-17.56, 0.3, None),
    (-8.81, 0.87, (1.7847, 26.3)),
    (11.64, 1.53, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8054562B2/example-1")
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
