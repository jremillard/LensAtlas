"""US10746974B2/embodiment-2: telephoto lens, 16 elements, 294 mm, f/2.91. Optiland 0.7.1.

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
    (144.139, 12.48, (1.48749, 70.45)),  # 1
    (-3771.86, 84.48, None),
    (56.164, 11.09, (1.437, 95.1)),
    (267.808, 1.98, None),
    (-15519.574, 1.2, (1.834, 37.16)),  # 5
    (65.249, 0.2, None),
    (55.105, 10.07, (1.437, 95.1)),
    (396.078, 7.78, None),
    (74.458, 3.45, (1.89286, 20.36)),
    (120.436, 0.15, None),  # 10
    (43.412, 1.4, (1.83481, 42.74)),
    (27.736, 10.63, (1.437, 95.1)),
    (117.105, 4.77, None),
    (INF, 3.39, None),  # 14: stop
    (538.862, 1.2, (1.603, 65.44)),  # 15
    (44.66, 13.42, None),
    (111.499, 1.2, (1.89286, 20.36)),
    (57.899, 4.21, (1.497, 81.54)),
    (-154.116, 5.37, None),
    (98.637, 3.84, (1.85025, 30.05)),  # 20
    (-59.68, 1.2, (1.62299, 58.16)),
    (30.718, 4.16, None),
    (-47.743, 1.2, (1.7725, 49.6)),
    (96.745, 4.65, None),
    (94.086, 3.73, (1.69895, 30.13)),  # 25
    (-79.597, 15.0, None),
    (56.16, 1.2, (1.94595, 17.98)),
    (38.997, 6.67, (1.66565, 35.64)),
    (487.453, 5.25, None),
    (INF, 2.2, (1.51633, 64.14)),  # 30
    (INF, 50.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10746974B2/embodiment-2")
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
