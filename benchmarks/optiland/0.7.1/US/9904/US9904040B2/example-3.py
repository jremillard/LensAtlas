"""US9904040B2/example-3: telephoto lens, 11 elements, 90 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 90 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (171.10816, 4.3, (1.53172, 48.84)),  # 1
    (-216.95802, 0.15, None),
    (50.87975, 6.0, (1.497, 81.61)),
    (INF, 0.15, None),
    (42.08665, 6.71, (1.618, 63.33)),  # 5
    (-147.07879, 3.0, (1.7495, 35.33)),
    (41.93466, 8.3, None),
    (INF, 3.5, None),  # 8: stop
    (-94.61489, 2.61, (1.95906, 17.47)),
    (-51.15155, 1.5, (1.65844, 50.88)),  # 10
    (37.19456, 15.5, None),
    (284.45806, 2.6, (1.497, 81.54)),
    (-87.31973, 0.1, None),
    (115.45097, 5.51, (1.83481, 42.72)),
    (-48.31101, 1.35, (1.6727, 32.1)),  # 15
    (40.98217, 10.0, None),
    (49.2122, 5.75, (1.713, 53.87)),
    (-62.20075, 7.5, None),
    (-51.68723, 1.35, (1.54814, 45.78)),
    (399.48375, 23.401, None),  # 20
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.011077, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9904040B2/example-3")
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
