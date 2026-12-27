"""US12320959B2/example-9: five-element camera lens with conic surfaces. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 2.72 / 4.0  # no F-number is given; only paraxial values are asked

L1 = L4 = L5 = (1.62, 23.5)
L2 = L3 = (1.63, 20.4)

ROWS = [  # radius, thickness, glass, K
    (INF, -0.26, None, 0),
    (1.6438, 0.5332, L1, -1.1939),
    (3.917, 0.2445, None, -58.922),
    (-10.3252, 0.22, L2, 94.2597),
    (-20.9459, 0.2287, None, 88.3212),
    (5.0509, 0.468, L3, -22.3665),
    (-11.8626, 0.2724, None, 5.3073),
    (-1.3035, 0.536, L4, 0.0376),
    (-0.7816, 0.1387, None, -2.1663),
    (-469, 0.65, L5, -99),
    (1.2713, 0.4382, None, -4.5309),
    (INF, 0.21, (1.52, 64.2), 0),
    (INF, 0.1616, None, 0),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd):
    lens = Optic("US12320959B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, conic) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, conic=conic, is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, EPD).paraxial.f2())}
for number in range(1, 6):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
print(json.dumps(out))
