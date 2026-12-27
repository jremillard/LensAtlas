"""US8223245B2/example-3: camera lens, 6 elements, 16.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.655, 2.2, (1.58144, 40.7)),  # 1
    (14.502, 2.5, None),
    (13.909, 4.49, (1.788, 47.4)),
    (-829.954, 0.2, None),
    (9.587, 4.5, (1.883, 40.8)),  # 5
    (21.846, 0.8, None),
    (-1893.4, 1.5, (1.92286, 18.9)),
    (5.819, 0.87, None),  # 8: stop
    (INF, 0.2, None),
    (7.524, 1.78, (1.92286, 18.9)),  # 10
    (6.524, 2.0, None),
    (10.717, 2.48, (1.883, 40.8)),
    (-21.255, 5.693964, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223245B2/example-3")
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
