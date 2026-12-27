"""US7787196B2/example-12: telephoto lens, 6 elements, 18.3 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 18.3 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.68, 4.35, (1.755, 52.3)),  # 1
    (66.97, 0.25, None),
    (INF, 1.25, None),  # 3: stop
    (-17.0, 0.61, (1.8467, 23.8)),
    (8.88, 3.4, (1.5831, 59.4)),  # 5
    (-18.77, 0.86, None),
    (18.21, 1.72, (1.755, 52.3)),
    (-120.68, 1.61, None),
    (-4.71, 1.58, (1.9229, 18.9)),
    (-4.77, 1.11, (1.713, 53.9)),  # 10
    (-9.08, 2.38, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7787196B2/example-12")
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
