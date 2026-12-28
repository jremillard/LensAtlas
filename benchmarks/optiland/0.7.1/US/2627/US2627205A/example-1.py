"""US2627205A/example-1: camera lens, 6 elements, 1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.486133  # um
STOP = 7
EPD = 1 / 2.3

ROWS = [  # radius, thickness, index at the wavelength
    (0.64174, 0.06108, 1.62856),  # 1
    (1.78419, 0.00394, None),
    (0.44511, 0.0729, 1.66758),
    (1.08963, 0.0729, None),
    (0.97278, 0.04138, 1.63245),  # 5
    (0.2754, 0.08867, None),
    (INF, 0.09556, None),  # 7: stop
    (-0.2754, 0.03941, 1.66045),
    (1.78419, 0.08079, 1.66782),
    (-0.40689, 0.00197, None),  # 10
    (3.63341, 0.05911, 1.70254),
    (-0.62343, 0.698, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2627205A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
