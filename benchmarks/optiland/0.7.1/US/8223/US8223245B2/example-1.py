"""US8223245B2/example-1: camera lens, 6 elements, 16.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.818, 2.5, (1.92286, 18.9)),  # 1
    (12.441, 1.78, None),
    (18.159, 3.39, (1.883, 40.8)),
    (-116.869, 0.2, None),
    (8.064, 3.25, (1.883, 40.8)),  # 5
    (15.874, 0.96, None),
    (16.881, 0.85, (1.92286, 18.9)),
    (6.717, 1.08, None),
    (INF, 0.37, None),  # 9: stop
    (25.436, 0.81, (1.6398, 34.5)),  # 10
    (5.437, 2.0, None),
    (9.752, 2.62, (1.788, 47.4)),
    (-17.458, 5.760999, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223245B2/example-1")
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
