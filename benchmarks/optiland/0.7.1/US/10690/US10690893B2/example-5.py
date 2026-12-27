"""US10690893B2/example-5: camera lens, 6 elements, 11.792 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 11.792 / 2.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.89012, 3.963, (1.74973, 53.03)),  # 1
    (5.98656, 7.215, None),
    (-15.44849, 2.754, (1.85, 22.5)),
    (14.52154, 3.464, (1.85, 30.08)),
    (-11.20047, 3.727, None),  # 5
    (INF, 8.066, None),  # 6: stop
    (254.13045, 6.176, (1.59522, 67.73)),
    (-26.22255, 11.914, None),
    (31.53699, 4.2, (1.7674, 51.26)),
    (-15.72009, 0.54, None),  # 10
    (-14.06175, 1.0, (1.95906, 17.47)),
    (-34.20829, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10690893B2/example-5")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
