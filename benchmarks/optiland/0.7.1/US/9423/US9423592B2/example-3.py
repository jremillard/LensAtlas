"""US9423592B2/example-3: telephoto lens, 12 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (112.6204, 3.4, (1.54671, 67.5)),  # 1
    (276.9647, 0.07, None),
    (66.7247, 6.64, (1.497, 81.54)),
    (638.4034, 2.45, None),
    (44.5807, 4.0, (1.5493, 64.42)),  # 5
    (65.5622, 3.53, None),
    (196.5022, 3.26, (1.51, 53.26)),
    (26.362, 9.36, (1.497, 81.54)),
    (146.5208, 0.07, None),
    (31.4791, 2.22, (1.55291, 45.08)),  # 10
    (22.4484, 8.87, None),
    (INF, 7.93, None),  # 12: stop
    (-45.1027, 2.23, (1.47999, 61.9)),
    (21.4086, 8.22, (1.497, 81.54)),
    (-81.0686, 0.07, None),  # 15
    (82.6603, 9.83, (1.5865, 62.33)),
    (-83.93, 1.48, None),
    (33.2678, 4.45, (1.84666, 23.78)),
    (18.9623, 4.89, None),
    (-45.3174, 2.27, (1.497, 81.54)),  # 20
    (43.2152, 3.1, None),
    (36.47, 4.23, (1.8044, 39.59)),
    (-100.2112, 21.12, None),
    (INF, 1.7, (1.51633, 64.14)),
    (INF, 3.73, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423592B2/example-3")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
