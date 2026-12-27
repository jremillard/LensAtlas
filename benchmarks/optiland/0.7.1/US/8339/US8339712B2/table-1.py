"""US8339712B2/table-1: camera lens, 17 elements, 81.5 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 81.5 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (179.636, 2.5, (1.834, 37.2)),  # 1
    (74.9086, 10.0, (1.49782, 82.6)),
    (-1035.68, 0.2, None),
    (79.3505, 9.0, (1.49782, 82.6)),
    (-556.1685, 4.81, None),  # 5
    (133.4658, 4.8, (1.78472, 25.7)),
    (-77.0017, 1.8, (1.8044, 39.6)),
    (123.6346, 4.0, None),
    (-175.3368, 1.7, (1.64, 60.1)),
    (37.3811, 3.5, (1.72825, 28.5)),  # 10
    (60.8225, 5.2, None),
    (-91.0525, 2.0, (1.795, 45.3)),
    (433.3106, 70.2, None),
    (73.1265, 5.5, (1.5168, 64.1)),
    (-83.8137, 0.2, None),  # 15
    (61.0089, 6.0, (1.5168, 64.1)),
    (-145.1031, 2.0, (1.80518, 25.4)),
    (209.2002, 3.99, None),
    (-72.8028, 2.0, (1.48749, 70.5)),
    (-154.907, 2.0, None),  # 20
    (INF, 36.42, None),  # 21: stop
    (121.3551, 4.0, (1.48749, 70.5)),
    (-103.9676, 0.1, None),
    (48.3824, 6.0, (1.48749, 70.5)),
    (-47.3576, 1.2, (1.834, 37.2)),  # 25
    (-522.9009, 8.55, None),
    (1784.6923, 3.7, (1.80518, 25.4)),
    (-30.0632, 1.1, (1.795, 45.3)),
    (39.3186, 55.537545, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8339712B2/table-1")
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
