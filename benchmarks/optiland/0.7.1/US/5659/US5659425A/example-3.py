"""US5659425A/example-3: microscope objective, 13 elements, 1.8 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.5

ROWS = [  # radius, thickness, index
    (8.373, 3.6566, 1.63636),  # 1
    (-13.3645, 2.1182, 1.50378),
    (3.7102, 6.3491, None),
    (-3.6004, 7.0984, 1.52944),
    (10.9329, 5.5793, 1.43875),  # 5
    (-6.6682, 0.3, None),
    (28.1461, 0.9, 1.6445),
    (7.7983, 4.0024, 1.43875),
    (-9.7321, 1.5962, None),
    (-5.3372, 1.0954, 1.6445),  # 10
    (69.6153, 5.0826, 1.43875),
    (-7.0602, 0.2, None),
    (10.0289, 5.3, 1.43875),
    (-10.1905, 1.0, 1.7865),
    (-26.133, 0.1999, None),  # 15
    (7.3492, 3.1452, 1.56907),
    (107.1427, 0.1992, None),
    (2.9864, 3.4356, 1.7865),
    (0.736, 0.43, 1.51633),
    (INF, 0.1329, 1.51548),  # 20
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5659425A/example-3")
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
