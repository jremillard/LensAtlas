"""US2443156A/table-1: camera lens, 5 elements, 100 mm, f/5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 100 / 5.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.77, 3.94, (1.697, 56.1)),  # 1
    (-206.8, 5.6, None),
    (INF, 5.0, None),  # 3: stop
    (-38.56, 3.16, (1.649, 33.8)),
    (-14.46, 1.52, (1.617, 36.6)),  # 5
    (16.59, 2.63, (1.62, 60.3)),
    (29.42, 16.6, None),
    (208.7, 3.95, (1.611, 58.8)),
    (-40.54, 73.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2443156A/table-1")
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
