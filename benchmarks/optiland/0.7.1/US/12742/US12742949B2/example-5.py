"""US12742949B2/example-5: telephoto lens, 21 elements, 499.98 mm, f/5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 499.98 / 5.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (165.9553, 7.2259, (1.497, 81.61)),  # 1
    (1118.6991, 5.9139, None),
    (78.0278, 12.7478, (1.437, 95.1)),
    (454.9471, 5.7283, None),
    (82.0549, 2.5, (1.6968, 55.46)),  # 5
    (61.6396, 30.2069, None),
    (65.939, 11.8209, (1.437, 95.1)),
    (-166.5051, 2.0, (1.7725, 49.63)),
    (82.4791, 4.8154, None),
    (45.3814, 5.1733, (1.437, 95.1)),  # 10
    (73.325, 20.4403, None),
    (93.6788, 1.4, (1.8707, 40.73)),
    (31.0049, 9.1421, (1.62004, 36.3)),
    (429.8293, 17.0185, None),
    (175.7816, 0.9, (1.497, 81.61)),  # 15
    (47.686, 25.2166, None),
    (46.7191, 3.4927, (1.437, 95.1)),
    (128.7495, 2.7269, None),
    (INF, 6.1727, None),  # 19: stop
    (-479.992, 6.4679, (1.437, 95.1)),  # 20
    (-115.9436, 1.122, None),
    (67.7872, 2.8066, (1.72825, 28.32)),
    (-60.9571, 0.9, (1.59282, 68.62)),
    (28.4378, 4.3934, None),
    (-107.6193, 0.9, (1.8707, 40.73)),  # 25
    (42.1364, 2.2, None),
    (24.773, 6.4089, (1.73037, 32.23)),
    (-60.2057, 1.67, None),
    (-56.4289, 1.0, (1.94594, 17.98)),
    (18.0984, 6.2978, (1.6727, 32.17)),  # 30
    (-213.9943, 0.2, None),
    (40.9517, 8.1326, (1.80809, 22.76)),
    (-18.5101, 1.0, (1.883, 40.81)),
    (66.1994, 4.4519, (1.75211, 25.05)),
    (-346.0767, 3.003, None),  # 35
    (-37.306, 1.0, (1.90043, 37.37)),
    (-123.7684, 47.674586, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742949B2/example-5")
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
