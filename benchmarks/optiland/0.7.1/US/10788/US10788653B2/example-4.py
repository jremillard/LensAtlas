"""US10788653B2/example-4: telephoto lens, 6 elements, 48.471 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 48.471 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.4835, 4.241, (1.73505, 54.5)),  # 1
    (93.10077, 5.424, None),
    (INF, 3.264, None),  # 3: stop
    (-23.89481, 3.836, (1.71553, 29.22)),
    (10.9026, 1.081, None),  # 5
    (25.69589, 3.729, (1.59522, 67.73)),
    (-23.77895, 5.928, None),
    (40.93421, 3.629, (1.85001, 41.92)),
    (-22.85744, 2.362, None),
    (-22.19668, 1.0, (1.85, 43)),  # 10
    (13.67892, 5.387, None),
    (74.35211, 4.873, (1.65733, 49.13)),
    (-13.58435, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.236, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-4")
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
