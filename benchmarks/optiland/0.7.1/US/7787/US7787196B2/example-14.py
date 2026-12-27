"""US7787196B2/example-14: camera lens, 5 elements, 15.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 15.5 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.51, 3.55, (1.755, 52.3)),  # 1
    (20.1, 0.36, None),
    (INF, 0.5, None),  # 3: stop
    (-15.36, 0.61, (1.8467, 23.8)),
    (13.0, 3.4, (1.8348, 42.7)),  # 5
    (-15.61, 0.15, None),
    (19.84, 3.0, (1.755, 52.3)),
    (399.17, 1.99, None),
    (-4.59, 2.34, (1.5814, 40.7)),
    (-9.03, 2.42, None),  # 10
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7787196B2/example-14")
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
print(json.dumps(out))
