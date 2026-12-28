"""US8107174B2/example-2: camera lens, 8 elements, 24.4 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 24.4 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.8751, 2.8, (1.603, 65.47)),  # 1
    (74.938, 0.1, None),
    (20.093, 1.0, (1.755, 52.29)),
    (8.3114, 3.8, None),
    (42.9059, 1.0, (1.49782, 82.56)),  # 5
    (14.2223, 4.0, None),
    (19.1522, 3.0, (1.71736, 29.52)),
    (-1286.6968, 1.0, None),
    (43.0642, 5.0, (1.49782, 82.56)),
    (-15.7069, 0.5, None),  # 10
    (INF, 1.5, None),  # 11: stop
    (-13.6078, 1.0, (1.90366, 31.27)),
    (41.2595, 0.9, None),
    (-25.4888, 2.0, (1.59319, 67.87)),
    (-11.7946, 0.1, None),  # 15
    (485.1036, 3.2, (1.603, 65.47)),
    (-14.7873, 37.998, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8107174B2/example-2")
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
