"""US9557540B2/table-2: telephoto lens, 19 elements, 294.894 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 294.894 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.798, 5.5, (1.48749, 70.23)),  # 1
    (192.463, 31.336, None),
    (67.537, 11.6, (1.497, 81.54)),
    (-650.917, 2.0, (1.734, 51.47)),
    (292.344, 27.708, None),  # 5
    (86.044, 2.0, (1.834, 37.16)),
    (41.513, 9.8, (1.48749, 70.23)),
    (-234.925, 1.115, None),
    (49.5, 7.9, (1.43875, 94.93)),
    (-120.588, 2.0, (1.755, 52.32)),  # 10
    (85.25, 3.176, None),
    (-159.12, 2.0, (1.8044, 39.59)),
    (185.28, 3.5, (1.8081, 22.76)),
    (-182.761, 2.755, None),
    (INF, 21.854, None),  # 15: stop
    (1235.721, 1.8, (1.84666, 23.78)),
    (-129.241, 0.1, None),
    (-129.241, 1.0, (1.713, 53.87)),
    (32.003, 22.511, None),
    (35.348, 1.0, (1.92286, 18.9)),  # 20
    (23.584, 5.3, (1.53996, 59.46)),
    (-95.147, 3.1, None),
    (210.359, 3.3, (1.84666, 23.78)),
    (-34.267, 0.9, (1.7725, 49.6)),
    (26.998, 3.917, None),  # 25
    (-40.458, 0.8, (1.72916, 54.68)),
    (52.932, 3.3, None),
    (64.666, 3.85, (1.72047, 34.71)),
    (-94.366, 1.022, None),
    (53.29, 8.1, (1.56732, 42.82)),  # 30
    (-28.431, 1.5, (1.92286, 18.9)),
    (-43.962, 33.359218, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557540B2/table-2")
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
