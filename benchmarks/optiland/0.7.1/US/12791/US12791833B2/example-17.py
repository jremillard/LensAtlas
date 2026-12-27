"""US12791833B2/example-17: camera lens, 11 elements, 8.23 mm, f/5.61. Optiland 0.7.1.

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
    (14.7572, 1.3018, (1.85478, 24.8)),  # 1
    (6.1786, 1.4509, None),
    (26.9372, 0.9998, (1.7995, 42.32)),
    (8.593, 1.2699, None),
    (42.0601, 1.0098, (1.651, 56.24)),  # 5
    (6.4719, 3.6282, (1.834, 37.17)),
    (-13.6604, 0.1002, None),
    (7.0008, 0.9999, (1.52841, 76.45)),
    (3.1793, 1.0544, None),
    (5.8076, 1.8628, (1.834, 37.16)),  # 10
    (7.6254, 1.0455, None),
    (INF, 0.5002, None),  # 12: stop
    (-18.6385, 2.5097, (1.69931, 51.12)),
    (-5.1996, 0.0998, None),
    (23.3879, 0.9998, (1.89286, 20.36)),  # 15
    (8.367, 0.4998, None),
    (15.1456, 4.3112, (1.497, 81.54)),
    (-6.6856, 0.7498, (1.7995, 42.32)),
    (-13.0377, 3.7616, None),
    (86.5578, 2.9311, (1.497, 81.54)),  # 20
    (-15.9019, 4.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.3512, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-17")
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
