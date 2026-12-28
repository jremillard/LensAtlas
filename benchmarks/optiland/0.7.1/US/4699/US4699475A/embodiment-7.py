"""US4699475A/embodiment-7: camera lens, 16 elements, 36.2 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 36.2 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.69, 1.3, (1.805, 25.3)),  # 1
    (58.13, 0.4, None),
    (66.23, 6.2, (1.603, 60.6)),
    (-128.09, 0.1, None),
    (33.14, 3.9, (1.603, 60.6)),  # 5
    (67.54, 1.0, None),
    (62.79, 1.0, (1.796, 45.5)),
    (17.07, 3.0, None),
    (-213.87, 3.5, (1.805, 25.3)),
    (-20.49, 1.0, (1.796, 45.5)),  # 10
    (-194.15, 2.7, None),
    (-21.48, 1.0, (1.713, 53.9)),
    (17.23, 3.5, (1.796, 40.9)),
    (-696.58, 11.72, None),
    (INF, 0.8, None),  # 15: stop
    (122.05, 4.0, (1.713, 53.9)),
    (-24.8, 0.4, None),
    (-21.54, 1.0, (1.805, 25.3)),
    (-38.91, 0.1, None),
    (35.07, 2.0, (1.568, 56)),  # 20
    (72.08, 10.84, None),
    (21.96, 4.0, (1.563, 60.8)),
    (34.58, 1.5, (1.796, 45.5)),
    (20.5, 2.0, None),
    (104.25, 4.0, (1.518, 60.3)),  # 25
    (-31.38, 0.1, None),
    (-95.95, 5.5, (1.563, 60.8)),
    (-16.37, 1.4, (1.796, 40.9)),
    (-45.88, 52.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4699475A/embodiment-7")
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
