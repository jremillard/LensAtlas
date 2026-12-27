"""US10788653B2/example-6: camera lens, 6 elements, 25.512 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 25.512 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.805, None),  # 1: stop
    (-10.09399, 1.025, (1.57927, 40.14)),
    (32.03424, 1.204, None),
    (-56.97976, 2.527, (1.8218, 45.82)),
    (-16.50326, 0.2, None),  # 5
    (35.91542, 3.578, (1.702, 56.4)),
    (-25.72621, 0.2, None),
    (30.30771, 4.873, (1.60298, 61.04)),
    (-39.17185, 5.293, None),
    (-65.61842, 1.0, (1.82407, 23.83)),  # 10
    (13.0888, 9.775, None),
    (70.4042, 3.235, (1.85, 41.31)),
    (-28.01034, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.86, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
