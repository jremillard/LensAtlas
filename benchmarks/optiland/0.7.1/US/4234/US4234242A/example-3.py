"""US4234242A/example-3: camera lens, 6 elements, 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.8

ROWS = [  # radius, thickness, index
    (97.968, 6.79, 1.76682),  # 1
    (3352.693, 0.19, None),
    (38.776, 8.05, 1.79713),
    (66.579, 2.52, None),
    (134.941, 1.94, 1.71714),  # 5
    (31.254, 11.58, None),
    (INF, 10.619, None),  # 7: stop
    (-32.533, 1.94, 1.64841),
    (-423.785, 9.6, 1.76682),
    (-40.463, 0.19, None),  # 10
    (760.402, 5.53, 1.71313),
    (-104.405, 74.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4234242A/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
