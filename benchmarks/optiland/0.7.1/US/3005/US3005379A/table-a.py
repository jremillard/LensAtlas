"""US3005379A/table-a: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.99, 18.24, (1.6779, 55.5)),  # 1
    (-456.9, 3.01, (1.6889, 31.2)),
    (296.75, 0.32, None),
    (38.38, 10.94, (1.67, 47.2)),
    (60.52, 4.49, (1.6166, 36.6)),  # 5
    (25.33, 11.21, None),
    (INF, 12.0, None),  # 7: stop
    (-34.69, 3.61, (1.6727, 32.2)),
    (126.21, 15.43, (1.6583, 57.3)),
    (-49.54, 0.32, None),  # 10
    (214.42, 9.5, (1.744, 44.9)),
    (-85.21, 57.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3005379A/table-a")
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
