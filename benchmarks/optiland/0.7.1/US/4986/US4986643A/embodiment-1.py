"""US4986643A/embodiment-1: telephoto lens, 9 elements, 105 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 105 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (89.135, 4.3, (1.6968, 55.6)),  # 1
    (-825.458, 0.2, None),
    (34.325, 6.0, (1.6968, 55.6)),
    (84.778, 2.0, None),
    (177.749, 2.0, (1.62588, 35.7)),  # 5
    (26.811, 21.92, None),
    (INF, 7.683, None),  # 7: stop
    (-30.223, 2.0, (1.64831, 33.7)),
    (-2217.934, 7.5, (1.6935, 53.7)),
    (-38.62, 0.2, None),  # 10
    (637.422, 4.3, (1.72, 50.2)),
    (-68.917, 3.331, None),
    (-91.534, 3.5, (1.80458, 25.5)),
    (-57.798, 13.03, None),
    (-43.991, 2.0, (1.79631, 40.9)),  # 15
    (79.429, 1.5, None),
    (80.085, 4.5, (1.74443, 49.5)),
    (-111.511, 42.154, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4986643A/embodiment-1")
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
