"""US6115188A/example-22: telephoto lens, 15 elements, 585.2 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 585.2 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 6.0, (1.51633, 64.1)),  # 1
    (INF, 1.5, None),
    (231.902, 17.1, (1.496999, 81.5)),
    (-822.901, 43.59, None),
    (150.427, 13.97, (1.496999, 81.5)),  # 5
    (2167.786, 2.59, None),
    (-949.347, 5.9, (1.834807, 42.7)),
    (242.065, 40.72, None),
    (114.154, 13.86, (1.43387, 95.1)),
    (4153.906, 0.5, None),  # 10
    (83.069, 5.0, (1.51633, 64.1)),
    (64.68, 45.86, None),
    (543.282, 4.65, (1.805181, 25.4)),
    (-253.137, 3.3, (1.834807, 42.7)),
    (130.218, 98.91, None),  # 15
    (INF, 7.02, None),  # 16: stop
    (138, 2.0, (1.846658, 23.9)),
    (65.924, 4.66, (1.603112, 60.6)),
    (-335.894, 12.07, None),
    (102.528, 2.75, (1.846658, 23.9)),  # 20
    (-341.854, 1.65, (1.603112, 60.6)),
    (47.129, 3.77, None),
    (-149.43, 1.6, (1.804, 46.6)),
    (105.15, 3.52, None),
    (121.151, 2.8, (1.72, 43.7)),  # 25
    (-888.536, 6.96, None),
    (79.378, 4.27, (1.7495, 35)),
    (-194.536, 1.9, (1.846658, 23.9)),
    (218.38, 12.0, None),
    (INF, 2.0, (1.51633, 64.4)),  # 30
    (INF, 103.78, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6115188A/example-22")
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
