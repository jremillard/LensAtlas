"""US12791833B2/example-14: camera lens, 11 elements, 8.23 mm, f/5.61. Optiland 0.7.1.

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
    (10.6742, 1.4669, (1.90366, 31.34)),  # 1
    (5.465, 1.5178, None),
    (26.3763, 0.9998, (1.83481, 42.74)),
    (7.9086, 1.5039, None),
    (INF, 1.0098, (1.59522, 67.73)),  # 5
    (6.4572, 3.3806, (1.83481, 42.74)),
    (-13.3974, 0.0999, None),
    (12.1424, 1.0, (1.497, 81.54)),
    (3.7528, 0.5855, None),
    (5.3881, 2.4982, (1.8044, 39.58)),  # 10
    (8.3634, 1.1612, None),
    (INF, 0.5001, None),  # 12: stop
    (-79.9993, 2.4335, (1.72916, 54.68)),
    (-6.564, 0.5263, None),
    (64.7984, 0.9998, (1.80809, 22.76)),  # 15
    (8.4934, 0.5936, None),
    (13.1015, 4.3313, (1.497, 81.54)),
    (-7.0425, 0.7498, (1.89286, 20.36)),
    (-11.7808, 3.2973, None),
    (INF, 2.4311, (1.89286, 20.36)),  # 20
    (-22.0672, 4.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.3385, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-14")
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
