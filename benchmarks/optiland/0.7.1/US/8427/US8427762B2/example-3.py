"""US8427762B2/example-3: camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2
HALF_FIELD = 12.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (138.034, 3.52, (1.84666, 23.9)),  # 1
    (738.082, 0.15, None),
    (47.229, 6.86, (1.59282, 68.6)),
    (227.689, 0.15, None),
    (35.26, 7.38, (1.59282, 68.6)),  # 5
    (155.898, 0.89, None),
    (196.102, 2.91, (1.76182, 26.5)),
    (26.967, 8.51, None),
    (INF, 3.18, None),  # 9: stop
    (-127.145, 2.49, (1.84666, 23.9)),  # 10
    (-59.326, 2.0, (1.51742, 52.4)),
    (40.977, 17.86, None),
    (120.512, 2.0, (1.84666, 23.9)),
    (32.454, 5.89, (1.804, 46.6)),
    (108.894, 7.18, None),  # 15
    (73.726, 6.76, (1.90366, 31.3)),
    (-185.255, 42.27, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427762B2/example-3")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
