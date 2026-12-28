"""US2824492A/example-3: telephoto lens, 6 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.59006, 0.08962, (1.5163, 64)),  # 1
    (-0.59499, 0.03142, (1.6727, 32.2)),
    (1.88654, 0.0047, None),
    (0.30683, 0.0547, (1.6228, 56.9)),
    (0.84308, 0.2055, None),  # 5
    (INF, 0.18997, None),  # 6: stop
    (-0.12739, 0.02328, (1.6727, 32.2)),
    (-0.15067, 0.01164, (1.623, 58.1)),
    (-0.48094, 0.06634, (1.5174, 52.2)),
    (-0.18829, 0.224, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2824492A/example-3")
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
