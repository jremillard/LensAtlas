"""US9671596B2/table-1: telephoto lens, 10 elements, 195.998 mm, f/3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 195.998 / 3.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (126.986, 6.449, (1.48749, 70.23)),  # 1
    (679.711, 2.0, None),
    (52.008, 10.412, (1.497, 81.54)),
    (133.435, 18.71, None),
    (72.403, 2.0, (1.7725, 49.6)),  # 5
    (30.114, 11.959, (1.497, 81.61)),
    (1931.805, 1.1, None),
    (46.268, 8.5, (1.497, 81.61)),
    (-90.298, 2.0, (1.6968, 55.53)),
    (50.008, 10.555, None),  # 10
    (INF, 11.0, None),  # 11: stop
    (-272.027, 2.1, (1.84666, 23.78)),
    (-58.125, 1.0, (1.65412, 39.68)),
    (33.116, 23.68, None),
    (156.817, 1.0, (1.7847, 26.29)),  # 15
    (59.134, 15.5, None),
    (67.376, 4.264, (1.834, 37.16)),
    (-111.407, 35.658379, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671596B2/table-1")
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
