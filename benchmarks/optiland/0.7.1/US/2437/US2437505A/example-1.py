"""US2437505A/example-1: camera lens, 4 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3478, 0.0756, (1.623, 60.3)),  # 1
    (-0.4201, 0.0252, (1.699, 30.3)),
    (4.97, 0.0406, None),
    (INF, 0.04, None),  # 4: stop
    (0.2344, 0.0867, (1.547, 45.8)),  # 5
    (-0.6301, 0.0302, (1.613, 57.6)),
    (0.1437, 0.5253, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2437505A/example-1")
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
