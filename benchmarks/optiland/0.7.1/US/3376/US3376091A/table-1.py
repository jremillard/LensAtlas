"""US3376091A/table-1: wide-angle lens, 8 elements, 100 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (122.75, 7.04, (1.4645, 65.8)),  # 1
    (25.49, 14.65, None),
    (34.89, 13.0, (1.717, 47.9)),
    (20.9, 16.48, (1.61405, 55.1)),
    (-21.48, 1.48, (1.56138, 45.3)),  # 5
    (360.27, 1.48, None),
    (INF, 1.48, None),  # 7: stop
    (-1052.61, 1.48, (1.56883, 56)),
    (23.84, 14.27, (1.61375, 56.3)),
    (-16.29, 12.89, (1.70181, 41.1)),  # 10
    (-34.74, 12.04, None),
    (-25.98, 4.27, (1.52015, 63.6)),
    (-128.32, 68.46, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3376091A/table-1")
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
