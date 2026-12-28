"""US4986643A/embodiment-5: telephoto lens, 9 elements, 105 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 105 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.543, 4.2, (1.6935, 53.7)),  # 1
    (2391.236, 1.2, None),
    (32.311, 5.4, (1.717, 48.1)),
    (71.416, 1.8, None),
    (109.137, 1.8, (1.6727, 32.2)),  # 5
    (24.231, 17.52, None),
    (INF, 5.462, None),  # 7: stop
    (-24.186, 1.8, (1.62588, 35.7)),
    (INF, 6.6, (1.6935, 53.7)),
    (-34.964, 0.2, None),  # 10
    (720.029, 4.2, (1.6935, 53.7)),
    (-51.038, 3.807, None),
    (-406.62, 3.6, (1.80458, 25.5)),
    (-62.284, 6.1, None),
    (-46.683, 1.5, (1.80454, 39.6)),  # 15
    (52.19, 10.0, None),
    (56.017, 5.3, (1.5168, 64.1)),
    (-153.69, 43.966, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4986643A/embodiment-5")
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
