"""US9952405B2/example-1: camera lens, 10 elements, 62.12 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 62.12 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.3262, 4.23, (1.95375, 32.32)),  # 1
    (66.8687, 0.13, None),
    (21.5069, 5.21, (1.48749, 70.24)),
    (111.0969, 0.05, None),
    (92.4044, 1.6, (1.69895, 30.13)),  # 5
    (15.4525, 7.908, None),
    (INF, 10.211, None),  # 7: stop
    (-18.1789, 2.36, (1.59282, 68.62)),
    (-15.633, 1.05, (1.5927, 35.31)),
    (-39.9853, 0.68, None),  # 10
    (-59.5014, 2.96, (1.788, 47.37)),
    (-32.4883, 0.1, None),
    (-93.3949, 3.65, (1.816, 46.62)),
    (-32.4022, 1.26, None),
    (200.7689, 6.93, (1.6968, 55.53)),  # 15
    (-42.01, 1.47, (1.60342, 38.03)),
    (INF, 4.87, None),
    (-85.0921, 1.44, (1.51633, 64.14)),
    (-328.1791, 30.0, None),
    (INF, 3.25, (1.5168, 64.2)),  # 20
    (INF, 0.8182, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-1")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
