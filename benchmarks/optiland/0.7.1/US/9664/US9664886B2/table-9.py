"""US9664886B2/table-9: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 25.2

ROWS = [  # radius, thickness, index
    (INF, 162.2, None),  # 1
    (108.373, 44.1565, 1.497),
    (-420.1585, 17.4045, None),
    (37.7218, 16.3353, 1.497),
    (-147.0718, 7.2894, 1.51633),  # 5
    (26.8628, 24.5481, None),
    (-39.8089, 12.9467, 1.72047),
    (77.0609, 27.5053, 1.43875),
    (-71.3383, 1.0, None),
    (196.7487, 10.569, 1.6968),  # 10
    (-109.7848, 8.7513, None),
    (-700.0, 43.5824, 1.85026),
    (-152.7466, 54.887315, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-9")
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
