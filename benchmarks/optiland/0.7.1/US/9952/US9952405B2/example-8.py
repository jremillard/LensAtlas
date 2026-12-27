"""US9952405B2/example-8: camera lens, 9 elements, 66.52 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 66.52 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.5849, 3.55, (1.883, 40.76)),  # 1
    (77.5887, 0.21, None),
    (25.6004, 5.44, (1.48749, 70.24)),
    (634.8097, 0.0383, None),
    (400.858, 1.88, (1.60342, 38.03)),  # 5
    (17.1994, 8.79, None),
    (INF, 9.21, None),  # 7: stop
    (-21.3086, 2.51, (1.72825, 28.46)),
    (-181.9249, 0.42, None),
    (-312.712, 5.44, (1.7859, 44.2)),  # 10
    (-32.0629, 0.12, None),
    (-396.9838, 5.44, (1.788, 47.37)),
    (-49.4639, 2.1, None),
    (1125.9577, 5.44, (1.6968, 55.53)),
    (-49.1602, 3.78, (1.60342, 38.03)),  # 15
    (-86.586, 5.44, None),
    (-53.9136, 2.51, (1.51633, 64.14)),
    (-1130.4433, 28.0, None),
    (INF, 3.0, (1.5168, 64.2)),
    (INF, 0.4694, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952405B2/example-8")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
