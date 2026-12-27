"""US10139600B2/example-6: camera lens, 14 elements, 108.53 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 108.53 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (87.9707, 4.6072, (1.91082, 35.25)),  # 1
    (265.6927, 0.1, None),
    (86.9451, 5.9801, (1.497, 81.61)),
    (-874.2744, 0.5169, None),
    (INF, 1.8503, (1.51742, 52.43)),  # 5
    (65.0251, 4.5996, (1.883, 39.22)),
    (158.2965, 1.7996, None),
    (INF, 1.7714, (1.6398, 34.49)),
    (31.9636, 10.3262, (1.55032, 75.5)),
    (INF, 5.4736, None),  # 10
    (INF, 4.3959, None),  # 11: stop
    (2965.9301, 3.5984, (1.86631, 21.68)),
    (-65.0753, 1.5185, (1.883, 39.22)),
    (52.652, 19.5212, None),
    (-270.6026, 3.8493, (1.55032, 75.5)),  # 15
    (-56.5189, 1.6333, (1.68893, 31.16)),
    (-114.5219, 0.1, None),
    (47.3377, 10.4058, (1.59282, 68.62)),
    (-83.0299, 1.8404, (1.76182, 26.61)),
    (83.0299, 9.5033, None),  # 20
    (111.7491, 6.8612, (2.001, 29.13)),
    (-104.9887, 18.8425, None),
    (-37.9292, 1.5636, (1.5168, 64.2)),
    (-576.1539, 20.7531, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0274, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-6")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
