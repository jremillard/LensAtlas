"""US12791833B2/example-10: camera lens, 12 elements, 8.22 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.672, 1.0075, (1.85478, 24.8)),  # 1
    (4.9567, 1.1703, None),
    (12.2517, 1.0002, (1.8515, 40.78)),
    (5.2603, 1.4075, None),
    (-20.3539, 1.0101, (1.53172, 48.84)),  # 5
    (5.7458, 3.5082, (1.8919, 37.13)),
    (-12.5565, 0.0998, None),
    (14.3596, 0.9998, (1.56732, 42.82)),
    (3.9194, 0.2482, None),
    (5.6596, 1.8957, (1.95375, 32.32)),  # 10
    (12.1285, 1.2072, None),
    (INF, 0.4998, None),  # 12: stop
    (30.6099, 2.3132, (1.755, 52.32)),
    (-7.168, 0.1, None),
    (INF, 1.0001, (1.80518, 25.42)),  # 15
    (7.3768, 2.668, None),
    (12.3007, 5.4697, (1.43875, 94.66)),
    (-5.6242, 0.7498, (1.94595, 17.98)),
    (-9.1013, 0.0998, None),
    (-19.7792, 0.7498, (1.94595, 17.98)),  # 20
    (-33.4034, 0.8956, None),
    (25.7206, 2.8218, (1.94595, 17.98)),
    (-36.0906, 0.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 3.8526, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-10")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
