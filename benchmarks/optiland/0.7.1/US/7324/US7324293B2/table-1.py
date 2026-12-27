"""US7324293B2/table-1: camera lens, 8 elements, 20.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.251, 2.51, (1.58667, 55.1)),  # 1: stop
    (176.873, 0.1, None),
    (16.734, 1.2, (1.80015, 47)),
    (7.655, 3.37, None),
    (34.173, 1.2, (1.804, 46.6)),  # 5
    (10.493, 3.56, None),
    (16.332, 3.24, (1.79614, 25.4)),
    (-117.039, 4.28, None),
    (345.109, 2.92, (1.54026, 46.4)),
    (-10.178, 1.0, (1.80699, 28.7)),  # 10
    (36.388, 0.82, None),
    (-130.278, 2.79, (1.497, 81.6)),
    (-10.689, 0.1, None),
    (-236.485, 2.11, (1.71345, 54.5)),
    (-20.38, 37.807443, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7324293B2/table-1")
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
