"""US2687063A/example-2: camera lens, 6 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7751, 0.1192, (1.623, 56.2)),  # 1
    (2.6375, 0.002, None),
    (0.6182, 0.2735, (1.653, 33.5)),  # 3: stop
    (0.3048, 0.3016, None),
    (-0.3227, 0.0755, (1.62, 36.2)),  # 5
    (0.3957, 0.2095, (1.623, 60.3)),
    (-0.5197, 0.002, None),
    (INF, 0.088, (1.612, 58.5)),
    (-1.102, 0.002, None),
    (1.7553, 0.0764, (1.612, 58.5)),  # 10
    (-1.443, 0.8136, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2687063A/example-2")
    lens.surfaces.add(index=0, thickness=INF)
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
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
