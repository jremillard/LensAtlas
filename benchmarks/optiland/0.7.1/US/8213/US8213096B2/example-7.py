"""US8213096B2/example-7: camera lens, 11 elements, 50 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 50 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.055, 2.82, (1.74949, 35.3)),  # 1
    (125.846, 0.2, None),
    (18.617, 4.49, (1.43875, 95)),
    (-930.122, 0.59, None),
    (35.289, 2.33, (1.58913, 61.1)),  # 5
    (45.773, 2.61, None),
    (-279.675, 5.0, (1.72046, 34.7)),
    (10.869, 4.98, None),
    (INF, 1.0, None),  # 9: stop
    (-14.762, 2.0, (1.48749, 70.2)),  # 10
    (14.547, 8.3, (1.497, 81.6)),
    (-22.939, 5.17, None),
    (53.232, 2.0, (1.48749, 70.2)),
    (30.445, 6.29, (1.43875, 95)),
    (-35.46, 1.0, None),  # 15
    (90.0, 6.06, (1.497, 81.6)),
    (-44.216, 6.95, None),
    (53.978, 5.6, (1.497, 81.6)),
    (-16.502, 1.5, (1.603, 65.4)),
    (66.412, 5.0, None),  # 20
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.79, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8213096B2/example-7")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
