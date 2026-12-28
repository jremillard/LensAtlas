"""US5321554A/table-4: wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 100 / 2.8

CONICS = {2: -1.0}  # surface: conic constant

ROWS = [  # radius, thickness, (index, Abbe number)
    (1319.491, 9.868, (1.7481, 52.3)),  # 1
    (108.017, 82.236, None),
    (288.869, 23.026, (1.713, 53.93)),
    (147.353, 108.552, (1.59507, 35.51)),
    (-1375.554, 1.315, None),  # 5
    (187.777, 9.868, (1.6516, 58.5)),
    (99.315, 32.894, None),
    (212.517, 16.447, (1.7481, 52.3)),
    (83.032, 114.728, (1.62004, 36.27)),
    (217.92, 1.315, None),  # 10
    (146.295, 13.157, (1.5168, 64.1)),
    (-986.512, 12.17, None),
    (INF, 12.172, None),  # 13: stop
    (120.646, 19.736, (1.5168, 64.1)),
    (-411.297, 6.578, (1.79668, 45.37)),  # 15
    (150.107, 11.184, None),
    (800.896, 4.605, (1.80384, 33.92)),
    (127.565, 34.21, (1.5168, 64.1)),
    (-136.158, 1.315, None),
    (589.798, 29.605, (1.5168, 64.1)),  # 20
    (-220.87, 248.442, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5321554A/table-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {"conic": CONICS[i]} if i in CONICS else {}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
