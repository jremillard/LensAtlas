"""US4099843A/embodiment-6: camera lens, 7 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.171, 10.22, (1.83481, 42.82)),  # 1
    (379.002, 0.19, None),
    (54.883, 10.78, (1.834, 37.19)),
    (81.41, 2.88, None),
    (126.319, 3.29, (1.72825, 28.46)),  # 5
    (34.304, 16.54, None),
    (INF, 17.41, None),  # 7: stop
    (-32.819, 3.11, (1.84666, 23.9)),
    (-105.769, 11.49, (1.6779, 55.33)),
    (-47.662, 0.19, None),  # 10
    (-163.417, 10.95, (1.7725, 49.6)),
    (-57.517, 0.19, None),
    (174.05, 5.82, (1.79952, 42.24)),
    (-435.498, 74.62, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4099843A/embodiment-6")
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
