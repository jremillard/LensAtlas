"""US8223245B2/example-2: camera lens, 6 elements, 16.34 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.34 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.522, 2.0, (1.834, 37.2)),  # 1
    (12.967, 4.5, None),
    (17.188, 3.8, (1.788, 41.4)),
    (-115.139, 0.2, None),
    (8.45, 4.01, (1.883, 40.8)),  # 5
    (15.983, 0.8, None),
    (25.492, 1.5, (1.92286, 18.9)),
    (4.907, 1.0, None),
    (INF, 0.35, None),  # 9: stop
    (21.074, 1.26, (1.92286, 18.9)),  # 10
    (13.212, 2.0, None),
    (11.854, 2.51, (1.883, 40.8)),
    (-20.201, 6.120066, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223245B2/example-2")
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
