"""US10620409B2/data-2: camera lens, 12 elements, 18.53 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 18.53 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.86, 10.0, (1.741, 52.64)),  # 1
    (-51.07, 1.0, (1.6485, 53.02)),
    (13.249, 3.26, None),
    (-117.854, 1.0, (1.6485, 53.02)),
    (16.15, 1.92, None),  # 5
    (139.885, 5.0, (1.79952, 42.23)),
    (-26.679, 2.64, None),
    (-14.086, 7.0, (1.757, 47.82)),
    (-17.407, 6.0, None),
    (INF, 0.97, None),  # 10: stop
    (42.208, 3.0, (1.51633, 64.14)),
    (22.786, 7.96, None),
    (49.524, 10.0, (1.497, 81.55)),
    (-23.795, 0.15, None),
    (93.809, 1.0, (1.6134, 44.27)),  # 15
    (22.796, 10.0, (1.497, 81.55)),
    (-19.427, 1.0, (1.6134, 44.27)),
    (-58.668, 0.15, None),
    (30.859, 1.0, (1.64, 60.08)),
    (16.853, 9.45, (1.497, 81.55)),  # 20
    (-330.628, 0.5, None),
    (INF, 24.0, (1.51633, 64.14)),
    (INF, 1.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10620409B2/data-2")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
