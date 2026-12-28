"""US7791825B2/table-3: camera lens, 8 elements, 100 mm, f/5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 277.72586
STOP = 8
EPD = 100 / 5.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.2957, 3.361, (1.88298688, 40.76)),  # 1
    (103.3874, 0.2, None),
    (40.0797, 3.8298, (1.61336019, 44.49)),
    (21.5114, 0.428354, None),
    (22.33, 4.3541, (1.5923998, 68.4)),  # 5
    (-532.7755, 1.379, (1.6377497, 42.41)),
    (25.5872, 7.37553, None),
    (INF, 6.161456, None),  # 8: stop
    (-25.5872, 1.379, (1.6377497, 42.41)),
    (532.7755, 4.3541, (1.5923998, 68.4)),  # 10
    (-22.33, 1.642433, None),
    (-21.5114, 3.8298, (1.61336019, 44.49)),
    (-40.0797, 0.2, None),
    (-103.3874, 3.361, (1.88298688, 40.76)),
    (-40.2957, 126.90085, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7791825B2/table-3")
    lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
    """Distance from the last surface of the table, for light from the object point on the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
