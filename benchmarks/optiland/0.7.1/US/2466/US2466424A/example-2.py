"""US2466424A/example-2: camera lens, 7 elements, 100 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.7, 5.8, (1.62, 60.4)),  # 1
    (118.4, 2.7, None),
    (36, 6.1, (1.697, 56.1)),
    (189, 5.0, (1.575, 41.4)),
    (24.2, 6.7, None),  # 5
    (INF, 5.0, None),  # 6: stop
    (-30.2, 4.2, (1.575, 41.4)),
    (297.8, 6.2, (1.62, 60.4)),
    (-40.7, 0.6, None),
    (INF, 5.5, (1.744, 45.8)),  # 10
    (-36.6, 2.1, (1.617, 38.5)),
    (-118.4, 74.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2466424A/example-2")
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
