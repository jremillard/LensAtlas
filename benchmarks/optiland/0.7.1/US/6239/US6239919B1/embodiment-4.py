"""US6239919B1/embodiment-4: camera lens, 11 elements, 392 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 392 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.5168, 64.1)),  # 1
    (INF, 1.0, None),
    (187.1041, 20.1, (1.49782, 82.52)),
    (-746.4748, 0.6, None),
    (200.0582, 20.1, (1.49782, 82.52)),  # 5
    (-396.5666, 2.1, None),
    (-372.8865, 7.0, (1.787971, 47.47)),
    (357.8219, 106.4, None),
    (78.174, 4.6, (1.796681, 45.37)),
    (52.62, 17.0, (1.49782, 82.52)),  # 10
    (699.21, 24.59533, None),
    (-490.708, 2.5, (1.80384, 33.89)),
    (67.859, 4.45, None),
    (-227.924, 6.7, (1.805182, 25.41)),
    (-45.153, 2.3, (1.64, 60.03)),  # 15
    (155.456, 27.44354, None),
    (INF, 1.3, None),  # 17: stop
    (263.755, 4.6, (1.6968, 55.6)),
    (-128.703, 2.24, None),
    (-58.397, 2.9, (1.80384, 33.89)),  # 20
    (-172.863, 0.6, None),
    (46400, 5.5, (1.64, 60.03)),
    (-66.68, 22.0, None),
    (INF, 7.2, None),
    (INF, 2.0, (1.5168, 64.1)),  # 25
    (INF, 83.53862, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6239919B1/embodiment-4")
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
