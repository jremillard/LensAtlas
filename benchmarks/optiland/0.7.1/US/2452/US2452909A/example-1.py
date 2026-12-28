"""US2452909A/example-1: camera lens, 6 elements, 1 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4184, 0.0161, (1.518, 60.3)),  # 1
    (-1.477, 0.01, (1.699, 30.5)),
    (2.286, 0.001, None),
    (0.1913, 0.0201, (1.518, 60.3)),
    (0.8582, 0.1205, None),  # 5
    (-2.51, 0.01, (1.699, 30.5)),
    (0.1446, 0.0573, None),
    (INF, 0.06, None),  # 8: stop
    (0.3464, 0.0251, (1.579, 40.4)),
    (-0.2279, 0.008, (1.623, 60.3)),  # 10
    (-2.174, 0.547, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2452909A/example-1")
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
