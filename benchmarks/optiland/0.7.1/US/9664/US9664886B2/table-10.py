"""US9664886B2/table-10: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5001

ROWS = [  # radius, thickness, index
    (INF, 82.2, None),  # 1
    (109.277, 30.0, 1.497),
    (-257.1081, 3.8857, None),
    (48.498, 25.5599, 1.497),
    (-52.4895, 13.3563, 1.51633),  # 5
    (26.6665, 10.0652, None),
    (-53.2581, 35.0, 1.72047),
    (76.7859, 31.0012, 1.43875),
    (-135.6727, 4.8645, None),
    (150.0768, 10.8424, 1.59522),  # 10
    (-96.7851, 1.0, None),
    (115.4106, 3.696, 1.85026),
    (162.4912, 79.5913, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-10")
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
