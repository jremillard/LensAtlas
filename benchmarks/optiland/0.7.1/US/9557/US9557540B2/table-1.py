"""US9557540B2/table-1: telephoto lens, 15 elements, 196.005 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 196.005 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.798, 5.5, (1.48749, 70.23)),  # 1
    (192.463, 31.336, None),
    (67.537, 11.6, (1.497, 81.54)),
    (-650.917, 2.0, (1.734, 51.47)),
    (292.344, 27.708, None),  # 5
    (86.044, 2.0, (1.834, 37.16)),
    (41.513, 9.8, (1.48749, 70.23)),
    (-234.925, 1.115, None),
    (45.444, 7.9, (1.497, 81.54)),
    (-132.611, 2.0, (1.804, 46.58)),  # 10
    (72.964, 3.759, None),
    (-111.443, 2.0, (1.673, 38.15)),
    (199.859, 3.5, (1.84666, 23.78)),
    (-144.42, 10.755, None),
    (INF, 7.194, None),  # 15: stop
    (1232.351, 1.8, (1.84666, 23.78)),
    (-114.388, 0.1, None),
    (-114.388, 1.0, (1.6968, 55.53)),
    (29.907, 23.263, None),
    (-43.009, 1.0, (1.6398, 34.46)),  # 20
    (59.8, 4.877, (1.883, 40.76)),
    (-48.263, 0.2, None),
    (93.666, 1.2, (1.7552, 27.51)),
    (34.987, 5.875, None),
    (37.03, 4.362, (1.5927, 35.31)),  # 25
    (-321.365, 32.768577, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557540B2/table-1")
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
