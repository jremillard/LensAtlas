"""US9285567B2/example-2: wide-angle lens, 9 elements, 1.951 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.951 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.87181, 1.0, (1.7725, 49.6)),  # 1
    (6.9526, 3.315, None),
    (39.06166, 2.0, (1.58913, 61.14)),
    (3.46891, 2.541, None),
    (7.97155, 0.713, (1.58913, 61.14)),  # 5
    (2.72836, 0.9, None),
    (8.03777, 2.833, (1.90366, 31.32)),
    (-8.03777, 2.26, (1.58913, 61.14)),
    (-3.95128, 0.1, None),
    (INF, 0.1, None),  # 10: stop
    (6.06997, 2.11, (1.58913, 61.14)),
    (-2.97518, 0.6, (1.84666, 23.78)),
    (6.066, 0.302, None),
    (INF, 2.0, (1.71299, 53.87)),
    (-5.50235, 0.1, None),  # 15
    (9.59296, 1.9, (1.7725, 49.6)),
    (INF, 0.5, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),  # 20
    (INF, 0.628, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285567B2/example-2")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
