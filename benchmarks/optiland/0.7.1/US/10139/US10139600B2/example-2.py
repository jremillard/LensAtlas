"""US10139600B2/example-2: camera lens, 14 elements, 107.27 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 107.27 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.3848, 3.5384, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (101.7009, 5.4244, (1.55032, 75.5)),
    (-630.137, 0.3749, None),
    (INF, 1.7116, (1.56732, 42.82)),  # 5
    (52.802, 5.6122, (1.883, 39.22)),
    (199.7038, 1.4361, None),
    (INF, 1.7023, (1.60342, 38.03)),
    (28.8426, 10.8019, (1.55032, 75.5)),
    (INF, 5.934, None),  # 10
    (INF, 4.5904, None),  # 11: stop
    (-327.2908, 3.5884, (1.84666, 23.88)),
    (-56.2879, 1.2056, (1.788, 47.37)),
    (49.3882, 17.8292, None),
    (-438.1328, 5.2541, (1.55032, 75.5)),  # 15
    (-37.9595, 1.5318, (1.61293, 37.01)),
    (-154.6615, 0.1, None),
    (48.3799, 10.1945, (1.59282, 68.62)),
    (-77.7556, 1.8396, (1.7847, 26.29)),
    (77.7556, 9.6988, None),  # 20
    (114.3439, 6.4986, (2.001, 29.13)),
    (-92.072, 19.3196, None),
    (-38.6067, 1.5176, (1.5168, 64.2)),
    (-155.0998, 23.7721, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0212, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-2")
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
