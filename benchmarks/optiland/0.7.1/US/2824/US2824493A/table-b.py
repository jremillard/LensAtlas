"""US2824493A/table-b: camera lens, 9 elements, 161.7 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # the stop is behind it, no result depends on that
EPD = 161.7 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.43, 14.08, (1.62041, 60.3)),  # 1
    (336.81, 0.21, None),
    (107.61, 19.06, (1.62041, 60.3)),
    (-374.06, 4.22, (1.76182, 26.5)),
    (262.27, 0.21, None),  # 5
    (52.1, 23.0, (1.62041, 60.3)),
    (31.02, 15.83, None),
    (131.98, 4.81, (1.69347, 53.5)),
    (28.47, 7.7, (1.53172, 48.9)),
    (125.71, 14.77, None),  # 10: stop
    (-30.2, 3.17, (1.6398, 34.6)),
    (90.18, 11.88, (1.65844, 50.8)),
    (-41.87, 0.21, None),
    (2359.37, 5.25, (1.74472, 44.7)),
    (-77.24, 72.2, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2824493A/table-b")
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
