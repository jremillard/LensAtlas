"""US9557540B2/table-3: telephoto lens, 19 elements, 392.014 mm, f/5.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 392.014 / 5.68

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
    (-182.761, 13.755, None),
    (INF, 11.28, None),  # 15: stop
    (101.605, 2.2, (1.69895, 30.13)),
    (-89.326, 1.0, (1.816, 46.62)),
    (34.78, 16.121, None),
    (-144.791, 1.0, (1.92286, 18.9)),
    (38.776, 5.3, (1.84666, 23.78)),  # 20
    (-59.7, 3.1, None),
    (-328.811, 3.3, (1.84666, 23.78)),
    (-34.76, 0.1, None),
    (-34.76, 0.9, (1.7725, 49.6)),
    (55.939, 1.692, None),  # 25
    (-199.51, 0.8, (1.7725, 49.6)),
    (46.239, 3.0, None),
    (51.079, 12.0, (1.64769, 33.79)),
    (-32.908, 1.2, (1.84666, 23.78)),
    (-119.52, 29.615, None),  # 30
    (37.374, 5.0, (1.51633, 64.14)),
    (226.417, 32.952791, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557540B2/table-3")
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
