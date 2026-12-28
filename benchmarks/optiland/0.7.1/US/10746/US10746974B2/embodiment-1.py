"""US10746974B2/embodiment-1: telephoto lens, 16 elements, 294 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 294 / 2.91
HALF_FIELD = 4.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (148.115, 10.72, (1.53775, 74.7)),  # 1
    (1742.774, 94.09, None),
    (58.521, 10.89, (1.437, 95.1)),
    (360.466, 1.47, None),
    (-10837.934, 1.2, (1.834, 37.34)),  # 5
    (65.782, 0.2, None),
    (54.916, 9.6, (1.437, 95.1)),
    (314.968, 5.14, None),
    (75.027, 3.6, (1.89286, 20.36)),
    (116.711, 0.15, None),  # 10
    (43.149, 1.4, (1.83481, 42.74)),
    (28.266, 10.81, (1.43875, 94.66)),
    (118.02, 5.24, None),
    (INF, 3.7, None),  # 14: stop
    (305.965, 1.2, (1.603, 65.44)),  # 15
    (43.554, 14.06, None),
    (108.935, 1.2, (1.89286, 20.36)),
    (57.999, 4.12, (1.497, 81.54)),
    (-176.044, 4.42, None),
    (80.957, 3.88, (1.85025, 30.05)),  # 20
    (-63.793, 1.2, (1.62299, 58.16)),
    (28.277, 4.89, None),
    (-48.817, 1.2, (1.7725, 49.6)),
    (97.543, 3.71, None),
    (91.588, 3.07, (1.69895, 30.13)),  # 25
    (-97.081, 7.12, None),
    (55.208, 1.2, (1.94595, 17.98)),
    (38.877, 5.66, (1.66565, 35.64)),
    (1625.39, 3.0, None),
    (INF, 2.2, (1.51633, 64.14)),  # 30
    (INF, 59.46, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-1")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
