"""US12189107B2/example-4: microscope scan lens, 9 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.49999

ROWS = [  # radius, thickness, index
    (INF, 53.4, None),  # 1
    (-25.0242, 12.5, 1.5168),
    (-54.1369, 6.0, None),
    (-640.8906, 9.5, 1.456),
    (-41.7085, 0.5, None),  # 5
    (178.2157, 12.5, 1.49782),
    (-42.4059, 2.7, 1.720467),
    (-108.8746, 0.2, None),
    (56.5598, 8.5, 1.59319),
    (-1309.3827, 0.2, None),  # 10
    (47.411, 7.5, 1.808095),
    (240.8185, 3.0, 1.738),
    (21.5861, 2.0, None),
    (21.7736, 14.5, 1.456),
    (-57.1461, 2.5, 1.6516),  # 15
    (31.4253, 30.5716, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
