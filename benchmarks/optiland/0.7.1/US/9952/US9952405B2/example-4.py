"""US9952405B2/example-4: camera lens, 10 elements, 64.88 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 64.88 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.9528, 4.4286, (1.83481, 42.72)),  # 1
    (67.2241, 0.2, None),
    (23.6128, 4.5011, (1.51633, 64.14)),
    (127.1184, 0.01, None),
    (112.8541, 1.014, (1.6398, 34.47)),  # 5
    (16.057, 8.8196, None),
    (INF, 8.837, None),  # 7: stop
    (-18.8301, 2.94, (1.59282, 68.62)),
    (-13.3804, 1.2701, (1.5927, 35.31)),
    (-66.6656, 0.3191, None),  # 10
    (-52.5261, 3.7804, (2.001, 29.13)),
    (-33.7983, 0.4204, None),
    (-320.6735, 4.2, (1.7432, 49.34)),
    (-39.2668, 1.26, None),
    (-2705.5138, 3.3597, (1.62334, 65.17)),  # 15
    (-93.3343, 4.2004, None),
    (-74.0, 2.3096, (1.67702, 31.64)),
    (288.4012, 0.8396, None),
    (3614.1596, 3.3604, (1.883, 40.8)),
    (-131.8879, 30.0, None),  # 20
    (INF, 3.0, (1.5168, 64.2)),
    (INF, 1.9578, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-4")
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
