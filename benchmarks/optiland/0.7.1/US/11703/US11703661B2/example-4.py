"""US11703661B2/example-4: telephoto lens, 17 elements, 100.56 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 100.56 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (169.301, 6.92, (1.6779, 55.3)),  # 1
    (-140.449, 0.15, None),
    (60.069, 3.9, (1.734, 51.5)),
    (179.181, 5.61, None),
    (-123.023, 1.8, (1.72825, 28.5)),  # 5
    (47.91, 1.6, None),
    (48.252, 4.73, (1.497, 81.5)),
    (-245.435, 0.3, None),
    (106.865, 3.24, (1.53775, 74.7)),
    (-160.965, 1.5, None),  # 10
    (-138.673, 1.4, (1.713, 53.9)),
    (38.647, 4.6, None),
    (-108.055, 1.35, (1.62299, 58.2)),
    (38.261, 3.87, (1.78472, 25.7)),
    (1725.722, 28.5, None),  # 15
    (INF, 2.14, None),
    (INF, 0.5, None),  # 17: stop
    (101.45, 4.54, (1.6935, 50.8)),
    (-74.783, 0.5, None),
    (113.453, 5.08, (1.618, 63.3)),  # 20
    (-45.503, 1.9, (1.8515, 40.8)),
    (-87.568, 8.27, None),
    (-54.351, 1.45, (1.95375, 32.3)),
    (112.373, 10.01, None),
    (118.615, 4.17, (1.6134, 44.3)),  # 25
    (-48.941, 23.1, None),
    (265.014, 5.14, (1.717, 47.9)),
    (-33.444, 1.6, (2.001, 29.1)),
    (-309.84, 3.0, None),
    (-59.951, 1.5, (1.762, 40.1)),  # 30
    (34.818, 4.21, (2.001, 29.1)),
    (121.9, 10.0, None),
    (INF, 1.26, (1.51633, 64)),
    (INF, 4.43, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703661B2/example-4")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
