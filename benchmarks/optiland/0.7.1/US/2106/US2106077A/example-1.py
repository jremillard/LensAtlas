"""US2106077A/example-1: camera lens, 7 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.486133  # um
STOP = 7
EPD = 100 / 1.9

ROWS = [  # radius, thickness, index at the wavelength
    (61.02, 5.535, 1.62812),  # 1
    (159.9, 0.242, None),
    (38.82, 6.585, 1.6178),
    (162.1, 6.343, None),
    (159.9, 2.929, 1.59183),  # 5
    (24.9, 10.09, None),
    (INF, 7.0, None),  # 7: stop
    (-28.56, 3.03, 1.59183),
    (INF, 1.656, 1.63585),
    (61.02, 7.999, 1.63108),  # 10
    (-43.1, 2.444, None),
    (371.1, 6.343, 1.64548),
    (-61.02, 70.45, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2106077A/example-1")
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
