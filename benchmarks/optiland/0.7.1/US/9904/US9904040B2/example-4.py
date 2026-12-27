"""US9904040B2/example-4: telephoto lens, 12 elements, 87.321 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 87.321 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (113.20817, 6.0, (1.56384, 60.67)),  # 1
    (-380.00065, 0.15, None),
    (70.0, 5.5, (1.497, 81.61)),
    (5887.83753, 0.15, None),
    (47.82264, 6.76, (1.618, 63.33)),  # 5
    (-144.23297, 1.59, (1.72047, 34.71)),
    (54.56241, 9.705, None),
    (INF, 4.794, None),  # 8: stop
    (-157.76582, 1.51, (1.63854, 55.38)),
    (28.56138, 2.85, (1.92286, 18.9)),  # 10
    (34.57598, 18.38, None),
    (97.87959, 4.0, (1.603, 65.44)),
    (-61.34955, 0.1, None),
    (411.38749, 6.01, (1.804, 46.58)),
    (-95.45173, 1.35, (1.6727, 32.1)),  # 15
    (36.32093, 7.5, None),
    (45.67941, 7.86, (1.883, 40.76)),
    (-35.68214, 2.0, (1.68893, 31.07)),
    (-384.43582, 3.662, None),
    (-57.41352, 1.35, (1.51633, 64.14)),  # 20
    (268.42823, 20.816, None),
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 2.009592, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9904040B2/example-4")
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
