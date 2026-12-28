"""US9069182B2/embodiment-8: microscope tube lens, 6 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5002

ROWS = [  # radius, thickness, index
    (INF, 212.0, None),  # 1
    (51.743, 11.0, 1.56907),
    (-354.9474, 1.0, None),
    (68.456, 8.9, 1.43875),
    (INF, 9.5, 1.72916),  # 5
    (40.114, 15.678, None),
    (-34.85, 5.0, 1.6134),
    (-74.841, 33.902, None),
    (128.699, 8.05, 1.741),
    (-91.221, 1.275, None),  # 10
    (-64.759, 4.8, 1.72151),
    (-117.308, 105.895, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9069182B2/embodiment-8")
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
