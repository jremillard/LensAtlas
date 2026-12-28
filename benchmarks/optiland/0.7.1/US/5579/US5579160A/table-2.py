"""US5579160A/table-2: camera lens, 11 elements, 294 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 294 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.1521, 9.0, (1.5186, 69.98)),  # 1: stop
    (2192.091, 1.8, None),
    (100.6163, 10.0, (1.49782, 82.52)),
    (-401.9355, 5.4, None),
    (-290.6599, 4.0, (1.75692, 31.62)),  # 5
    (385.4505, 35.6, None),
    (75.9182, 1.9, (1.64, 60.03)),
    (29.0411, 10.0, (1.49782, 82.52)),
    (181.9675, 4.51604, None),
    (-474.9897, 4.7, (1.75692, 31.62)),  # 10
    (-57.5926, 2.5, (1.64, 60.03)),
    (65.5807, 2.2, None),
    (-1460.4334, 2.5, (1.7481, 52.3)),
    (76.1382, 11.67843, None),
    (180.9306, 4.5, (1.4645, 65.77)),  # 15
    (-56.3652, 0.548, None),
    (-45.6832, 6.0, (1.80458, 25.5)),
    (-268.6981, 4.3, None),
    (1546.8469, 4.0, (1.7552, 27.61)),
    (-66.6445, 120.265, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5579160A/table-2")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
