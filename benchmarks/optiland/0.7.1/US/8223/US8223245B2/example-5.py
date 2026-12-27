"""US8223245B2/example-5: camera lens, 6 elements, 16.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.103, 2.0, (1.80518, 25.4)),  # 1
    (10.512, 0.92, None),
    (11.906, 4.09, (1.883, 40.3)),
    (2744.38, 0.2, None),
    (7.726, 2.74, (1.883, 40.8)),  # 5
    (12.582, 0.8, None),
    (18.419, 0.8, (1.92286, 18.9)),
    (5.599, 1.0, None),  # 8: stop
    (INF, 1.35, None),
    (38.529, 0.75, (1.51742, 52.4)),  # 10
    (6.605, 1.0, None),
    (9.144, 2.96, (1.816, 46.6)),
    (-18.269, 5.888361, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223245B2/example-5")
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
