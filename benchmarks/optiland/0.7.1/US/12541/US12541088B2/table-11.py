"""US12541088B2/table-11: camera lens, 7 elements, 1 mm, f/5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 5.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2096, (1.768, 71.7)),  # 1
    (INF, 0.1677, None),
    (3.3566, 0.2348, (1.90043, 37.37)),
    (0.8846, 0.2348, None),
    (INF, 0.4, (2.001, 29.13)),  # 5
    (INF, 0.0139, None),
    (INF, 0.5041, (2.001, 29.13)),
    (INF, 0.6886, (2.001, 29.13)),
    (INF, 0.5031, (2.001, 29.13)),
    (INF, 0.0293, None),  # 10: stop
    (INF, 0.4863, (2.1042, 17.02)),
    (-3.3566, 0.4807, None),
    (2.2523, 0.7044, (1.6968, 55.53)),
    (-2.8912, 0.2935, (1.92286, 20.88)),
    (1.8691, 0.1174, None),  # 15
    (4.0425, 0.6457, (1.95375, 32.32)),
    (-2.1684, 0.0839, None),
    (INF, 0.26, (1.69895, 30.13)),
    (1.5244, 0.8385, (1.804, 46.53)),
    (-14.5231, 0.4074, None),  # 20
    (INF, 1.5932, (2.001, 29.13)),
    (INF, -0.02584, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-11")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
