"""US10139600B2/example-3: camera lens, 14 elements, 106.94 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 106.94 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (110.1353, 3.4495, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (99.4077, 5.5109, (1.55032, 75.5)),
    (-630.137, 0.3633, None),
    (INF, 1.7116, (1.56732, 42.82)),  # 5
    (52.9064, 5.6714, (1.883, 39.22)),
    (211.7495, 1.3537, None),
    (INF, 1.7018, (1.60342, 38.03)),
    (28.9785, 10.7364, (1.55032, 75.5)),
    (INF, 5.9336, None),  # 10
    (INF, 4.6727, None),  # 11: stop
    (-307.9404, 3.5884, (1.85896, 22.73)),
    (-57.5212, 1.2056, (1.788, 47.37)),
    (49.417, 17.7604, None),
    (-438.0952, 5.7397, (1.55032, 75.5)),  # 15
    (-34.7529, 1.5321, (1.61293, 37.01)),
    (-161.1969, 0.1, None),
    (48.7483, 10.4064, (1.59282, 68.62)),
    (-76.6654, 1.84, (1.76182, 26.52)),
    (76.6654, 9.4094, None),  # 20
    (115.143, 6.992, (2.001, 29.13)),
    (-92.0934, 19.3196, None),
    (-38.2519, 1.5635, (1.5168, 64.2)),
    (-140.3347, 23.8233, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0178, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-3")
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
