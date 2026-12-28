"""US2824494A/table-a: camera lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.83, 6.71, (1.67003, 47.2)),  # 1
    (156.25, 1.27, None),
    (39.67, 8.93, (1.69347, 53.5)),
    (168.32, 3.52, (1.66446, 35.9)),
    (25.89, 10.21, None),  # 5
    (INF, 11.0, None),  # 6: stop
    (-30.2, 3.17, (1.6398, 34.6)),
    (90.18, 11.88, (1.65844, 50.8)),
    (-41.87, 0.21, None),
    (2359.37, 5.25, (1.74472, 44.7)),  # 10
    (-77.24, 72.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2824494A/table-a")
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
