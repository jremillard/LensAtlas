"""US8427763B2/table-25: camera lens, 9 elements, 32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.9228, 4.24, (1.59319, 67.87)),  # 1
    (198.4893, 0.1, None),
    (25.2661, 3.45, (1.59319, 67.87)),
    (61.0768, 0.1, None),
    (21.7621, 5.6, (1.816, 46.62)),  # 5
    (22.6394, 1.41, None),
    (59.865, 1.3, (1.6727, 32.1)),
    (10.4447, 4.02, None),
    (INF, 5.42, None),  # 9: stop
    (-10.7127, 1.3, (1.6727, 32.1)),  # 10
    (100.409, 3.97, (1.816, 46.62)),
    (-19.6771, 0.1, None),
    (-237.5005, 3.65, (1.755, 52.32)),
    (-23.2086, 1.2, None),
    (35.4041, 4.81, (1.883, 40.76)),  # 15
    (-38.2481, 1.5, (1.80518, 25.42)),
    (568.356, 7.9, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.498667, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-25")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
