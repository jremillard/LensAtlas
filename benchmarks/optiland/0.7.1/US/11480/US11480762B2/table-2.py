"""US11480762B2/table-2: camera lens, 7 elements, 25.04 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 25.04 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-76.911, 2.3, (1.49126, 41.4)),  # 1
    (20.531, 10.25, None),
    (35.884, 6.5, (1.86397, 30.3)),
    (-60.357, 0.5, None),
    (20.897, 7.0, (1.73608, 42.4)),  # 5
    (-194.71, 3.0, (1.8843, 20.4)),
    (23.39, 3.16, None),
    (INF, 2.26, None),  # 8: stop
    (-34.145, 2.0, (1.8843, 20.4)),
    (23.383, 2.14, None),  # 10
    (111.228, 5.0, (1.73608, 42.4)),
    (-23.225, 0.5, None),
    (22.008, 5.0, (1.73608, 42.4)),
    (470.761, 12.39, None),
    (INF, 1.0, (1.45175, 23.6)),  # 15
    (INF, 2.5, None),
    (INF, 0.5, (1.45175, 23.6)),
    (INF, 1.97, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480762B2/table-2")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
