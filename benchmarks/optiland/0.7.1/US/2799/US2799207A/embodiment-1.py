"""US2799207A/embodiment-1: camera lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.347219, 0.07573, (1.62041, 60.3)),  # 1
    (0.904131, 0.00132, None),
    (0.309462, 0.06236, (1.7552, 27.5)),
    (0.215955, 0.1249, None),
    (INF, 0.12002, None),  # 5: stop
    (-0.228743, 0.01324, (1.71736, 29.5)),
    (1.69089, 0.09492, (1.69067, 54.9)),
    (-0.320794, 0.00132, None),
    (-2.83857, 0.0662, (1.7552, 27.5)),
    (-0.538549, 0.7361, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2799207A/embodiment-1")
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
