"""US3771853A/embodiment-3: zoom lens, 11 elements, 28.85 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.85 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.201, 2.0, (1.52, 70.1)),  # 1
    (28.743, 11.5, None),
    (-744.562, 4.2, (1.80411, 46.4)),
    (-70.591, 1.3, (1.44628, 67.2)),
    (29.871, 30.3905, None),  # 5
    (39.507, 4.5, (1.61117, 55.8)),
    (-32.141, 1.1, (1.8411, 43.3)),
    (-65.335, 0.1, None),
    (18.809, 3.0, (1.54072, 47.2)),
    (60.333, 4.0, None),  # 10
    (INF, 0.8, None),  # 11: stop
    (-117.506, 1.7, (1.6968, 55.6)),
    (-19.07, 1.0, (1.80454, 39.5)),
    (19.373, 1.0864, None),
    (889.704, 0.7, (1.72825, 28.3)),  # 15
    (22.348, 2.4, (1.8411, 43.3)),
    (-53.729, 0.5, None),
    (-55, 4.8, (1.76684, 46.6)),
    (-24.222, 37.768, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3771853A/embodiment-3")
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
