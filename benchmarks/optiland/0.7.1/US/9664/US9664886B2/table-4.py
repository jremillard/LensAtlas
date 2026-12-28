"""US9664886B2/table-4: microscope tube lens, 8 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5331

ROWS = [  # radius, thickness, index
    (INF, 197.606, None),  # 1
    (47.7341, 11.1697, 1.497),
    (-103.5787, 3.3443, None),
    (-95.8974, 4.5224, 1.6516),
    (-4981.427, 1.8525, None),  # 5
    (84.0206, 14.2254, 1.497),
    (152.7909, 6.2341, 1.51633),
    (54.2161, 21.4746, None),
    (-33.2007, 7.938, 1.83481),
    (141.3339, 7.7303, 1.43875),  # 10
    (-43.4424, 14.4918, None),
    (-3446.5792, 5.7559, 1.59522),
    (-101.9063, 0.4627, None),
    (141.6394, 12.183, 1.85026),
    (978.5669, 86.2206, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-4")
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
