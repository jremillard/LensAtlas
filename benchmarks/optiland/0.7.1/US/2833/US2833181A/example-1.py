"""US2833181A/example-1: camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.8, 5.79, (1.52542, 64.5)),  # 1
    (-42.63, 1.89, (1.66755, 41.9)),
    (64.55, 20.11, None),
    (INF, 6.0, None),  # 4: stop
    (62.95, 2.63, (1.691, 54.8)),  # 5
    (-182.82, 31.89, None),
    (-25.79, 1.58, (1.54814, 45.9)),
    (-72.08, 36.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2833181A/example-1")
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
