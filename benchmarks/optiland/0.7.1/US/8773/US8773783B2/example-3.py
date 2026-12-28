"""US8773783B2/example-3: camera lens, 10 elements, 132.3 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 132.3 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (163.099, 5.26, (1.8, 29.8)),  # 1
    (272.833, 3.17, None),
    (59.399, 10.8, (1.59282, 68.6)),
    (177.117, 14.29, None),
    (44.158, 6.47, (1.6968, 55.5)),  # 5
    (94.8, 2.5, (1.63555, 22.7)),
    (541.026, 4.0, (1.80518, 25.4)),
    (32.38, 9.17, None),
    (INF, 34.35, None),  # 9: stop
    (-36.014, 2.5, (1.69895, 30.1)),  # 10
    (-160.612, 2.52, None),
    (-72.736, 7.97, (1.83481, 42.7)),
    (-41.856, 0.15, None),
    (105.321, 6.96, (1.7725, 49.6)),
    (-194.34, 1.5, None),  # 15
    (-2009.882, 2.5, (1.48749, 70.2)),
    (68.03, 5.33, (1.834, 37.2)),
    (136.664, 43.23, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8773783B2/example-3")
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
