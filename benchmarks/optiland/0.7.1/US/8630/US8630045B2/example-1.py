"""US8630045B2/example-1: zoom lens, 14 elements, 4.57 to 89.1 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d20, d27
    1: (4.57, 1.65, 0.9, 48.33, 15.51, 8.33),
    2: (89.1, 2.88, 46.49, 2.74, 17.52, 6.31),
}


def rows(d8, d15, d20, d27):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (495.8662, 2.0, (1.805181, 25.42)),  # 1
        (61.8722, 5.22, None),
        (254.3889, 4.3, (1.496999, 81.54)),
        (-149.6168, 0.1, None),
        (74.0147, 5.5, (1.48749, 70.23)),  # 5
        (-4649.767, 0.1, None),
        (47.5, 6.2, (1.712995, 53.87)),
        (758.7485, d8, None),
        (83.6319, 0.8, (1.882997, 40.76)),
        (9.4908, 4.5, None),  # 10
        (-39.0578, 0.7, (1.834807, 42.71)),
        (31.8462, 0.2, None),
        (18.1423, 3.81, (1.808095, 22.76)),
        (-38.1685, 0.75, (1.834807, 42.71)),
        (1688.8852, d15, None),  # 15
        (INF, 3.5, None),  # 16: stop
        (91.4644, 2.0, (1.84666, 23.78)),
        (-63.7798, 4.01, None),
        (-20.0399, 0.8, (2.000694, 25.46)),
        (-29.0203, d20, None),  # 20
        (43.0687, 3.0, (1.603112, 60.64)),
        (-49.273, 0.1, None),
        (44.3302, 0.8, (1.84666, 23.78)),
        (16.0677, 4.21, (1.496999, 81.54)),
        (-123.4309, 0.1, None),  # 25
        (27.1428, 3.0, (1.754999, 52.32)),
        (87.0734, d27, None),
        (INF, 12.8, (1.701546, 41.1)),
        (INF, 3.55, (1.516798, 64.2)),
        (INF, 2.21, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8630045B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
