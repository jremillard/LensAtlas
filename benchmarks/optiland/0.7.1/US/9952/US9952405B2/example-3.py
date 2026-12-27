"""US9952405B2/example-3: camera lens, 10 elements, 65.74 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 65.74 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.9959, 4.58, (1.83481, 42.72)),  # 1
    (67.981, 0.2, None),
    (24.4138, 4.31, (1.51633, 64.14)),
    (149.7073, 0.039, None),
    (140.7795, 0.84, (1.6398, 34.47)),  # 5
    (15.8829, 10.1617, None),
    (INF, 7.5, None),  # 7: stop
    (-18.1394, 2.94, (1.59282, 68.62)),
    (-13.1502, 1.27, (1.5927, 35.31)),
    (-66.667, 0.27, None),  # 10
    (-54.1978, 3.76, (2.001, 29.13)),
    (-35.0404, 0.42, None),
    (-180.8773, 4.0, (1.7432, 49.34)),
    (-38.7183, 1.26, None),
    (INF, 3.78, (1.72916, 54.68)),  # 15
    (-105.3546, 2.53, (1.68893, 31.07)),
    (209.9896, 5.41, None),
    (224.9639, 3.78, (1.883, 40.8)),
    (-224.9639, 30.0, None),
    (INF, 3.0, (1.5168, 64.2)),  # 20
    (INF, 1.9285, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-3")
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
