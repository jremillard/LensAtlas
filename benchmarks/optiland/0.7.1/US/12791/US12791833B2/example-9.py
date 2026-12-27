"""US12791833B2/example-9: camera lens, 12 elements, 8.22 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.0998, 0.9999, (1.85478, 24.8)),  # 1
    (5.1326, 1.1394, None),
    (14.3241, 1.0002, (1.8515, 40.78)),
    (5.1176, 1.3922, None),
    (-27.8278, 1.0101, (1.53172, 48.84)),  # 5
    (5.6606, 3.4601, (1.8919, 37.13)),
    (-12.3368, 0.0998, None),
    (14.8803, 0.9998, (1.56732, 42.82)),
    (4.0891, 0.2963, None),
    (5.5237, 1.9495, (1.95375, 32.32)),  # 10
    (12.167, 1.0264, None),
    (INF, 0.4998, None),  # 12: stop
    (28.7989, 2.2417, (1.755, 52.32)),
    (-7.8263, 0.1001, None),
    (-59.0524, 1.0001, (1.80518, 25.42)),  # 15
    (7.0041, 1.5402, None),
    (9.2035, 7.1204, (1.43875, 94.66)),
    (-5.0594, 0.7502, (1.94595, 17.98)),
    (-8.7848, 0.1001, None),
    (-23.3588, 0.7498, (1.497, 81.54)),  # 20
    (-34.3122, 0.6462, None),
    (32.3761, 2.7987, (1.94595, 17.98)),
    (-28.8505, 0.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 3.8354, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-9")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
