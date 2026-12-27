"""US9638890B2/example-6: wide-angle lens, 10 elements, 4.121 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 4.121 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.11452, 2.837, (1.51633, 64.14)),  # 1
    (127.231, 0.1, None),
    (15.81414, 1.253, (1.84666, 23.78)),
    (5.60824, 3.883, None),
    (-28.52275, 3.977, (1.6228, 57.05)),  # 5
    (7.17645, 2.211, None),
    (36.23205, 3.01, (1.618, 63.33)),
    (7.53791, 4.294, (1.8061, 33.27)),
    (-18.38807, 1.67, None),
    (INF, 5.423, None),  # 10: stop
    (228.45717, 3.346, (1.48749, 70.24)),
    (-6.09012, 0.8, (1.84666, 23.78)),
    (-13.17053, 0.2, None),
    (18.0038, 2.865, (1.71299, 53.87)),
    (-25.24241, 0.1, None),  # 15
    (11.27333, 0.81, (1.90366, 31.31)),
    (5.88952, 3.783, (1.497, 81.54)),
    (INF, 5.0, None),
    (INF, 0.9, (1.51633, 64.14)),
    (INF, 2.401, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638890B2/example-6")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
