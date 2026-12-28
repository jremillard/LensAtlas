"""US12189107B2/example-3: microscope scan lens, 9 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50006

ROWS = [  # radius, thickness, index
    (INF, 53.35, None),  # 1
    (-25.0182, 10.0, 1.5168),
    (-53.7878, 8.5, None),
    (-504.7816, 9.0, 1.49782),
    (-41.7126, 0.5, None),  # 5
    (224.3104, 12.5, 1.49782),
    (-41.0225, 2.7, 1.720467),
    (-116.3799, 0.2, None),
    (56.0783, 9.0, 1.59319),
    (-582.1135, 0.2, None),  # 10
    (45.7256, 7.0, 1.808095),
    (179.3373, 3.0, 1.738),
    (21.6575, 2.0, None),
    (21.7592, 14.5, 1.456),
    (-50.7847, 2.5, 1.64),  # 15
    (30.2698, 30.3911, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-3")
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
