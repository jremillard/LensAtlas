"""US12791833B2/example-15: camera lens, 11 elements, 8.23 mm, f/5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.3026, 1.0001, (1.80809, 22.76)),  # 1
    (5.9103, 1.6293, None),
    (26.429, 0.9998, (1.79952, 42.24)),
    (9.4461, 1.4202, None),
    (INF, 1.0098, (1.618, 63.32)),  # 5
    (6.9299, 3.6557, (1.834, 37.17)),
    (-13.6738, 0.0998, None),
    (7.2597, 1.4739, (1.52841, 76.45)),
    (3.3522, 0.9424, None),
    (5.8766, 1.7905, (1.834, 37.17)),  # 10
    (7.7497, 1.1185, None),
    (INF, 0.4998, None),  # 12: stop
    (INF, 2.6295, (1.6993, 51.11)),
    (-5.8734, 0.0998, None),
    (33.6713, 0.9998, (1.80809, 22.76)),  # 15
    (7.9332, 2.4041, None),
    (16.1563, 4.2077, (1.497, 81.54)),
    (-6.7304, 0.7498, (1.85478, 24.8)),
    (-12.015, 1.9916, None),
    (INF, 2.355, (1.6727, 32.1)),  # 20
    (-23.6162, 4.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.3589, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-15")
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
