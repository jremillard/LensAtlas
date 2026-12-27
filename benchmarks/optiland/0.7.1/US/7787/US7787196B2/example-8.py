"""US7787196B2/example-8: camera lens, 6 elements, 15.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 15.7 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.2, 3.16, (1.834, 37.2)),  # 1
    (19.38, 0.3, None),
    (INF, 0.5, None),  # 3: stop
    (-13.91, 0.61, (1.6727, 32.1)),
    (6.09, 3.87, (1.713, 53.9)),  # 5
    (-13.01, 0.23, None),
    (20.77, 3.0, (1.8348, 42.7)),
    (341.18, 1.62, None),
    (-5.07, 1.81, (1.8467, 23.8)),
    (-9.62, 1.76, (1.5168, 64.2)),  # 10
    (-9.26, 2.38, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7787196B2/example-8")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
