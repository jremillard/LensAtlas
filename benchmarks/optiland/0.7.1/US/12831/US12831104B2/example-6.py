"""US12831104B2/example-6: camera lens, 16 elements, 79.983 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 79.983 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (110.5878, 4.985, (1.963, 24.11)),  # 1
    (283.6905, 0.1, None),
    (63.6059, 4.396, (2.0033, 28.27)),
    (89.9017, 3.0, None),
    (80.0, 5.55, (1.6935, 53.2)),  # 5
    (383.6873, 1.2, (1.8929, 20.36)),
    (84.9195, 5.586, None),
    (48.6443, 1.0, (1.8467, 23.78)),
    (28.2642, 0.248, None),
    (28.4061, 10.976, (1.497, 81.61)),  # 10
    (231.2679, 2.922, None),
    (INF, 1.3, None),  # 12: stop
    (267.2771, 1.5, (1.623, 58.16)),
    (36.6616, 3.0, (1.859, 22.73)),
    (35.7069, 18.706, None),  # 15
    (-36.0649, 1.0, (1.738, 32.33)),
    (92.6451, 8.19, (1.7725, 49.62)),
    (-48.8133, 0.1, None),
    (64.0592, 4.832, (1.7725, 49.6)),
    (306.986, 1.122, None),  # 20
    (88.0545, 5.785, (1.9229, 20.88)),
    (-184.9624, 1.3, None),
    (140.5931, 1.505, (1.691, 54.82)),
    (48.6168, 8.887, None),
    (83.3736, 11.265, (1.8515, 40.78)),  # 25
    (-30.3564, 1.0, (1.8081, 22.74)),
    (-217.6682, 3.835, None),
    (-42.0504, 1.0, (1.7783, 23.91)),
    (-2185.7734, 10.111, None),
    (INF, 1.6, (1.5168, 63.88)),  # 30
    (INF, 1.002296, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-6")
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
