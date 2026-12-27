"""US12541088B2/table-13: camera lens, 7 elements, 1 mm, f/5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 5.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2136, (1.768, 71.7)),  # 1
    (INF, 0.1709, None),
    (3.637, 0.2392, (2.0509, 26.94)),
    (1.0039, 0.2136, None),
    (INF, 0.4075, (2.001, 29.13)),  # 5
    (INF, 0.0142, None),
    (INF, 0.5136, (2.001, 29.13)),
    (INF, 0.7016, (2.001, 29.13)),
    (INF, 0.5126, (2.001, 29.13)),
    (INF, 0.0299, None),  # 10: stop
    (24.3553, 0.4955, (2.1042, 17.02)),
    (-3.8839, 0.4272, None),
    (2.3785, 0.8202, (1.804, 46.53)),
    (-2.3785, 0.2891, (1.89286, 20.36)),
    (1.9044, 0.1196, None),  # 15
    (-85.572, 0.6408, (1.90043, 37.37)),
    (-1.8181, 0.0854, None),
    (INF, 0.2648, (1.72825, 28.46)),
    (1.7045, 0.6835, (1.804, 46.53)),
    (-4.2735, 0.3445, None),  # 20
    (INF, 1.6233, (1.55919, 53.9)),
    (INF, -0.025324, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-13")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
