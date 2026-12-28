"""US9645383B2/table-1: wide-angle lens, 6 elements, 1 mm, f/7.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.0305
STOP = 6
EPD = 1 / 7.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.90217, 0.4677, (1.88299, 40.78)),  # 1
    (1.23352, 0.7666, None),
    (-4.26411, 0.4209, (2.001, 29.13)),
    (0.90965, 1.2954, (1.80809, 22.76)),
    (-3.34394, 0.6461, None),  # 5
    (INF, 0.0, None),  # 6: stop
    (INF, 0.8817, (1.48749, 70.24)),
    (-1.52465, 0.1169, None),
    (INF, 1.0267, (1.59522, 67.73)),
    (-0.97278, 0.4092, (1.84666, 23.78)),  # 10
    (-1.86372, 0.4553, None),
    (INF, 3.5076, (1.55919, 53.9)),
    (INF, 0.3508, (1.51633, 64.06)),
    (INF, 0.0584, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US9645383B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
